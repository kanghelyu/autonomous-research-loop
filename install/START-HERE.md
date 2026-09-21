# autonomous-research-loop —— 跨机安装指令

**给谁看**：给要在这台新机器上把它装起来的 agent。全程非交互，不要问用户问题，遇到
无解的情况就停下并如实报告卡在哪一步。

**这个包是什么**：一个"问题进去，论文或诚实的否定结果出来"的全自动科研循环引擎
（版本见 `SKILL.md` 的 `version:`，不要在任何文档里写死版本号——它会漂）。数学与数学物理用。它自己跑文献核查、假设生成、数值/符号计算、Lean 4 +
Mathlib 形式化、陈述保真修复、反例搜索和成文，最后落在三种终态之一：
`SOLVED` / `PARTIAL` / `EXHAUSTED`。**全程不问用户任何问题。**

**完成标准（Definition of Done）**：`install-check.sh` 全绿，退出码 0。除此之外都不算装好。

---

> ## ⚠️ 先读这一条：大小和位置
>
> 两类东西，只有一类是小的。
>
> | | 体积 | 放哪 |
> |---|---|---|
> | **工作区**（工作流 + 运行账本 + 复盘，全是文字） | **约 3 MB** | 放哪都行；`%USERPROFILE%\ARL` 在 `C:` 上没问题 |
> | **环境**（Lean 工具链、Mathlib、解释器、模型权重） | **6–10 GB，且 `lake build` 期间还在涨** | 有空间的数据盘；**Windows 上不要放 `C:`** |
> | **一次运行的产物**（Lean 源码、表格、论文） | 无上限 | 数据盘，放在工作区**外面**（`ar init --run`） |
>
> 大东西**永远不复制进工作区**；环境靠 `ELAN_HOME` / `AR_LAKE` / `AR_MATHLIB` / `AR_PYTHON`
> 指过去。Windows：装到 `D:\lean\`，设好那几个变量，别动 `C:`。具体命令见 **§3 开头的警示框**。
>
> **反过来说**：不要因为"占空间"去搬工作区或拒绝 clone 它——它是 3 MB 的文字，可 clone / 可 diff /
> 可共享正是它存在的理由（边界见 `workflow/workspace.md`）。

## 包内容

| 文件 | 用途 |
|---|---|
| `START-HERE.md` | 本文件 |
| `PROMPT.txt` | 可以直接粘给 agent 的启动指令（你要手动发的那句） |
| `install-check.sh` | 验收脚本：探测依赖 + 跑引擎自检 + 三套断言 + 端到端 fixture |
| `mcp-lean-lsp.json` | Lean 语言服务器的 MCP 配置片段，要合并进本机配置 |
| `MANIFEST.txt` | 包内每个文件的 sha256，用来确认传输没损坏 |
| `attach.sh` | 把工作区挂进本机每个 skills 目录（换成符号链接，副本会被移到一边而不删除） |
| `WEEKLY-PROMPT.md` | 粘给每周定时任务的那段指令：它只指向 `workflow/maintenance.md` |
| `autonomous-research-loop/` | 工作区本体（v3.0.0，不含 `.git`，不含账本） |
| `SKILL-FEEDBACK.md` | **提案，不是规则**：使用这套引擎的研究会话报回来的缺陷与教训，等待维护者裁决。**不要照着它改 skill，也不要把它当成本机的行为规范。** |

---

**关于 `SKILL-FEEDBACK.md`**：这是"改 skill 要走提案"这条规则的产物 —— 研究运行发现缺陷时
写在这里，由维护者决定是否落地。目前的条目包括两条值得注意的：一条是**判据冻结没有覆盖
`comment`/`gaps`**（于是某条 claim 的冻结部分是真的、未冻结的散文却断言了一个假定理，而改掉
那段散文不会动到任何一个被 hash 的字节）；另一条是**文献核查只查到摘要页会双向出错**——
"这个先例不存在"这种**否定**结论和肯定结论一样未经核实，而在新颖性判断里更危险，因为它
看着像尽职、实际在抬高新颖性。两条都还只是提案。

## 0. 先看清楚"什么必须装、什么可以晚点装"

| 组件 | 必需？ | 不装的后果 |
|---|---|---|
| Python **3.9+**（3.12+ 更好） | **必需** | 什么都跑不了。实测通过：3.9.6 与 3.13.12 |
| `sympy` | **强烈建议** | 符号通道全部 `SKIP`，恒等式类断言永远停在 `open` |
| elan + Lean 4 工具链 | 想做形式化就要 | 三个 Lean 通道 `SKIP`，**定理类断言无法被验证**（见 §5 的重要后果） |
| mathlib4（已编译） | 同上 | 同上；这是唯一吃时间的一步 |
| `uv` + `lean-lsp-mcp` | 可选 | agent 没有 Lean 语言服务器可调，写证明只能靠试错 |
| `ar mathatlas` 相关 | **不用装** | 那是独立的离线快照，循环本身不需要它；要用它才装 `numpy onnxruntime tokenizers` |

**核心引擎只用 Python 标准库。** 唯一第三方依赖是 `sympy`，而且是给生成的计算脚本用的。

---

## 1. 装工作区（一份，全机 agent 共用）

**`SKILL.md` 现在是一个指针**：54 行，只说工作区在哪、先读哪三个文件。工作流本体在工作区里，
全机所有 agent 读同一份 —— 所以工作流一更新，所有 agent 同时更新，没有"同步"这件事。

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
sh "$WS/install/attach.sh"           # 把工作区挂进本机所有 skills 目录
sh "$WS/install/attach.sh" --check   # 复查：谁指向这里、谁自己留了一份
cd "$WS"
```

从压缩包装（没有 git 历史）：把 `autonomous-research-loop/` 放到一个固定位置当工作区，
再跑同一个 `attach.sh`：

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
mkdir -p "$WS" && cp -R ./autonomous-research-loop/. "$WS"/
sh "$WS/install/attach.sh"
```

`attach.sh` 会把每个 skills 目录里的 `autonomous-research-loop` 换成指向工作区的**符号链接**；
如果那里已经有一份**副本**，它先把副本移到 `<skills-dir>/.arl-fork-backup-<日期>/` 再建链接 ——
不删除，因为分叉本身就是"这是怎么发生的"的证据。`scripts/check_shared.py` 是同一个检查的
独立入口，退出码 1 表示有 agent 没指向工作区。

`WORKBUDDY_CONFIG_DIR` 是该安装的配置根，skills 在 `$WORKBUDDY_CONFIG_DIR/skills/`。
`attach.sh` 自己会发现这些目录，**先让它报一遍，别猜。**

装完立刻自检（两种布局都认）：

```sh
sh "$WS/install/install-check.sh"
python3 "$WS/scripts/check_shared.py"
```

> ⚠️ **绝不要"复制一份 skill 到别的目录"。** 复制**指针**是安全的（它只写了一个路径，且会
> 指向同一个工作区）；复制**工作流**就是分叉。这台机器上曾有两份完整副本
> （`~/.workbuddy/skills/` 与 `~/.workbuddy-ai/skills/`），分叉之后五个版本的守卫对真正需要
> 它们的运行完全不可见。想在别处改工作流：把 `ARL_WORKSPACE` 指过去，别复制。

---

## 2. Python 与 sympy

```sh
python3 --version                     # 需要 >= 3.9（3.9.6 与 3.13.12 实测通过）
python3 -m pip install sympy
python3 -c 'import sympy; print(sympy.__version__)'
```

如果 `pip` 报 `externally-managed-environment`（Homebrew / Debian 的常见情况），**不要加
`--break-system-packages`**，建一个 venv 并让引擎用它：

```sh
python3 -m venv ~/.arl-venv
~/.arl-venv/bin/pip install sympy
export AR_PYTHON=~/.arl-venv/bin/python      # 引擎的入口脚本认这个变量
```

入口 `scripts/ar` 的解析顺序是：`AR_PYTHON` → `~/.workbuddy-ai/binaries/python/envs/default/bin/python`
→ `python3` → `python`。它自己在找不到 sympy 时会打印警告，不会静默降级。

---

## 3. Lean 工具链（唯一耗时的一步，约 6–10 GB）

> ⚠️ **不要装在系统盘（Windows 的 `C:`）。** 工具链 + 编译好的 Mathlib 是 6–10 GB，`lake build`
> 期间还会继续涨。装到有空间的数据盘，然后**用环境变量指过去**：
>
> ```sh
> # Windows（Git Bash）：装在 D 盘，别动 C 盘
> export ELAN_HOME=/d/lean/elan            # PowerShell: $env:ELAN_HOME="D:\lean\elan"
> export AR_LAKE=/d/lean/elan/bin/lake
> export AR_MATHLIB=/d/lean/mathlib4
> # 运行目录同理，别落在 C 盘的用户目录里
> #   ar init --run /d/arl-runs/<slug>
> ```
>
> **工作区本身不受这条限制**：它是 3 MB 的文字（文档 + 记录），放哪都行——它里面**不放**工具链、
> Mathlib、解释器、模型权重，也不放运行的重产物（Lean 源码、表格、论文留在 `--run` 目录）。
> 这条边界见 `workflow/workspace.md`。

只在需要形式化时做。命令如下（macOS / Linux 同）：

```sh
# 1) elan 本体 + 固定版本的 Lean 工具链
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none
export PATH="$HOME/.elan/bin:$PATH"
elan toolchain install leanprover/lean4:v4.35.0-rc2
elan default leanprover/lean4:v4.35.0-rc2

# 2) mathlib4，放在引擎会自动找到的位置之一
git clone https://github.com/leanprover-community/mathlib4 ~/mathlib4
cd ~/mathlib4 && cat lean-toolchain        # 必须与上面装的版本一致；不一致就按它重装
lake exe cache get                          # 拉预编译缓存。不做这步会从源码编译，小时级
lake build                                  # 可选但建议：让 MCP 首次调用 lake serve 不超时
```

引擎的搜索顺序（`scripts/arlib/lean.py`，**照它来，别自创路径**）：

- `lake`：环境变量 `AR_LAKE` → `PATH` 里的 `lake` → `~/.elan/toolchains/*/bin/lake`
- `mathlib4`：`AR_MATHLIB` → `~/WorkBuddy AI/*/lean/mathlib4` → `~/mathlib4` →
  `~/lean/mathlib4` → `~/projects/mathlib4` → `/opt/mathlib4`

所以放 `~/mathlib4` 最省事；放别处就 `export AR_MATHLIB=/path/to/mathlib4`。

**如果工具链装到一半失败**（macOS 上沙箱化环境中解压产物会带 `com.apple.provenance`
扩展属性，导致 elan 最后一步 `rename` 报 `Operation not permitted`）：剥离该属性后手动改名：

```sh
find ~/.elan/toolchains/*.tmp -exec xattr -c {} + 2>/dev/null
mv ~/.elan/toolchains/leanprover--lean4---v4.35.0.tmp ~/.elan/toolchains/leanprover--lean4---v4.35.0-rc2
elan toolchain list
```

---

## 4. 配 MCP（Lean 语言服务器）

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv tool install lean-lsp-mcp
```

把 `mcp-lean-lsp.json` 里的 `lean-lsp` 条目**合并**进这台机器的 agent MCP 配置
（`$WORKBUDDY_CONFIG_DIR/mcp.json`，通常是 `~/.workbuddy/mcp.json` 或
`~/.workbuddy-ai/mcp.json`）的 `mcpServers` 下——**只加这一条，不要覆盖整个文件**。

```json
"lean-lsp": {
  "type": "stdio",
  "command": "/Users/YOU/.local/bin/uvx",
  "args": ["lean-lsp-mcp"],
  "env": {
    "PATH": "/Users/YOU/.elan/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
    "LEAN_LOG_LEVEL": "WARNING"
  }
}
```

把两处 `/Users/YOU` 换成这台机器的真实家目录（必须是**绝对路径**）。三个要点：

1. **`PATH` 里必须有 `~/.elan/bin`**，否则服务器找不到 `lake`/`lean`。
2. **不要写 `ELAN_HOME`**，也不用写 `--lean-project-path`，前提是 elan 装在默认的 `~/.elan`
   且该工具链已装好。
3. **不写 `--lean-project-path` 时，调用工具必须传绝对文件路径。** 传相对路径不会报错，
   而是静默返回空结果 `{}` —— 很容易被误读成"服务器坏了"。

**MCP 服务器写入配置后不会自动启用**：让用户在连接器管理界面点一次 **Trust**，或重启会话。

---

## 5. 验收：跑 `install-check.sh`

```sh
cd ~/Desktop/arl-handoff        # 或你解压出来的位置
sh install-check.sh
```

它会探测 Python / sympy / Lean / mathlib，然后跑 `check_docs.py`、三个测试套件
（51 + 16 + 21 条断言）和一个端到端 fixture。**全绿且退出码 0 才算装好。** 任何一项 FAIL
都要在报告里给出原始输出，不要只说"大致可用"。

## 6. 第一次真跑

```sh
AR=~/Desktop/arl-handoff/autonomous-research-loop/scripts/ar
mkdir -p ~/arl-runs && sh $AR init --run ~/arl-runs/first --question "你的研究问题原话"
sh $AR next    --run ~/arl-runs/first     # 读这个文件，按它的指示做
sh $AR status  --run ~/arl-runs/first
```

然后按 `WORKFLOW.md` 的 operating procedure 循环。**先读这三个，按顺序**：

1. `SKILL.md` —— 54 行的指针，告诉你工作区在哪；
2. `WORKFLOW.md` —— 操作契约：五条硬保证、phase 机、命令、硬规则、验证电池、anchor；
3. `workflow/ledgers.md` —— 这次运行必须记录什么、记到哪、用哪个命令；
   跑完之后按 `workflow/retrospective.md` 复盘。

`references/` 里的东西按需读，不要一次性全读进去。

**账本是循环的一部分，不是收尾形式。** `ar init` 的同时 `ledger.py open` 开一条记录，
缺陷一发现就 `ledger.py issue` 记下来，`ar finish` 之后 `ledger.py retro` 写复盘，
最后 `close`（没有复盘会被拒绝）。所有运行记录都落在工作区里，由每周定时任务统一复查。

---

## 7. 这台机器上踩过的坑（照做，能省你几小时）

1. **`bash` 的 `grep`/`find` 在某些环境会静默返回空**，会被误读成"代码里没有这个符号"。
   查内容用 `python3` 或 `rg`，别信 `grep` 的空结果。
2. **不要在沙箱里装 elan**（见 §3 的 provenance 问题）。用普通终端装。
3. **`sympy` 缺失是静默的**：符号通道整体 `SKIP`，断言停在 `open`，看起来像"还没跑"而不是
   "装错了"。装完一定用 §2 的最后一行验证。
4. **`ar` 的两种调用方式**：`sh scripts/ar <cmd>`，或把 `scripts/` 放进 `PYTHONPATH` 后
   `python3 -c 'from arlib.cli import main; main()'`。**不要**用 `python3 -m arlib.cli`，
   `arlib` 不在那条路径上。
5. **`ar run --fixture solved` 需要 Mathlib**，约 3–8 分钟；`exhausted` 和 `fabrication`
   只要几秒，先跑它们。
6. **三类文件，三种权限**（写在 `WORKFLOW.md` 的 "What a run may edit"）：账本
   （`runs/`/`issues/`/`retro/`）**必须写**；工作流（`WORKFLOW.md`、`workflow/`、`README.md`、
   `install/`、`agents/`）只能在**复盘阶段**改，且必须引用这次运行演示出来的缺陷；**引擎**
   （`scripts/arlib/**`、gate、channel、`check_docs.py`、测试）**运行期间一律不准改** —— 把
   缺陷连同证据写进 issue 账本（`--layer engine`），由没有运行在跑的每周维护任务落地。
   理由：引擎是"什么算结果"的判据来源，由被判的一方重写判据，结果就是没有两次运行按同一套
   规则判定。
7. **沙箱里看不到工作区外的工具链。** 实测（2026-09-21）：agent 沙箱内的进程访问
   `~/.elan`、`~/mathlib4` 会直接"文件不存在"，而同一路径在沙箱外存在——表现为三个 Lean 通道
   集体 `SKIP`，看起来像"没装 Lean"。诊断时用**同一个进程**去 `ls`，不要用另一个 shell 的结果
   下结论。
   **解法是把工具链放到沙箱能看见的位置，并显式 `AR_LAKE` / `AR_MATHLIB` 指过去——不是把它塞进
   共享工作区。** 工作区装的是**知识与历史**（工作流、运行账本、复盘），不是环境：工具链、Mathlib、
   解释器、模型权重都是机器状态，几 GB、每台机器不同，塞进去会让这份工作区没法 clone / diff /
   审阅，而"可以共享"正是它存在的唯一理由。本机"没有工具链 / 沙箱看不见"这个**事实**（不是工具链
   本身）写进 `LOCAL.md`，下一个 agent 就不必重新诊断一遍。
8. **`lake exe cache get` 是必须做的**，否则 `lake` 会从源码编译 mathlib：那是**小时级**而不是
   秒级的差别。
9. **查引理不要交给 Lean。** 本地 clone + ripgrep 离线查（本机实测 8536 个 `.lean`）是毫秒级且
   精确；交给 elaborator 反复试错，每次试错都是一次完整的 import。语义检索（记得形状/含义但不
   记得名字）才用 LSP 的搜索工具。
10. **不要拿 `lake build` 当检查手段。** 它会触发上游改动引发的下游全量重编译。检查一个文件就用
   `lake env lean FILE`。
11. **改动引擎后，必须用真的老解释器编译一遍。** 打包时踩到的实例：`arlib/driver.py` 里一行
   f-string 在表达式内部用了反斜杠转义，这是 PEP 701 才允许的语法 —— 在写它的机器上
   （Python 3.12+）编译通过，在 3.9/3.10/3.11 上直接 `SyntaxError`，**整个引擎起不来**。
   注意 `ast.parse(src, feature_version=(3,9))` **抓不到**这个（该标志没有完整实现这条限制），
   只有 `python3.9 -m py_compile` 才抓得到。已修，但这是加新代码时的常规检查：

   ```sh
   find scripts -name '*.py' -exec /usr/bin/python3 -m py_compile {} +
   ```

---

## 8. 这个包里**没有**什么，以及为什么

- **没有 Lean 工具链和 mathlib4**（约 6–10 GB，压缩包只有 1.3 MB）。按 §3 装。
- **没有 `.git`**。这是一个快照，不是仓库克隆。要拿历史去
  `github.com/kanghelyu/autonomous-research-loop`（私有）。
- **没有 `examples/` 里的绝对路径的还原**：三个示例 run 里的绝对路径已压缩为 `~`，
  它们是**证据**（由当时的代码产出），不要为了让某个检查通过而重新生成。

---

## 9. 装好之后必须向用户报告的三件事

1. `install-check.sh` 的完整输出与退出码。
2. Lean 与 sympy 的实际状态：`lake --version` 的原文、`elan show` 在 mathlib4 目录里的
   原文、`python3 -c 'import sympy; print(sympy.__version__)'` 的原文。
   如果任一缺失，**直接说明哪些通道会因此长期 `SKIP`** —— 具体后果是：`formal` 类型的断言
   无法被判定为 `verified`，运行最多只能到 `PARTIAL`。
3. MCP 的 Trust 状态。这一步只能用户点，agent 替不了。
