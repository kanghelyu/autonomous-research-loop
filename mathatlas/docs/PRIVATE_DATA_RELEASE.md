# 私有资料交付 — 2026-09-07 / P0299

用户已明确批准在私有项目中与Leo共享真实资料。科研仍停在P0298，没有恢复推理、训练、评审或数学来源采集。本次只做离线归档及GitHub上传。

资料放在[私有Release](https://github.com/haozhengding1628/mathatlas-university/releases/tag/checkpoint-p0298-private-data-20260907)，不加入Git源码树。下载需要具有该私有仓库访问权限；Leo须先接受协作者邀请。只有仓库拥有者与已接受邀请的协作者可以通过其GitHub权限访问，不应据此保证无人能再复制资料。

## 分包与用途

- `evaluation_records_P0298.zip`：487个真实评测目录文件，以及64个决策/进展/结果Markdown记录、两个历史配置文件和资料说明。含题目、gold、模型答案和控制映射；只用于私有复核，不能作为卡片/embedding来源。逐文件SHA256在包内`BUNDLE_MANIFEST.json`。
- `corpus_ccby_v1_20260907.zip`：432卡、5,252块、13来源，CC BY 4.0；IACR来源额外核实冻结PDF摘要与采集manifest绑定。仅导出既有文本记录，不包含第三方原始PDF、图片或完整archive。
- `stacks_gfdl_legacy_2078_v1.zip`：2,078张Stacks卡，独立GFDL包，包含许可全文、归属和修改说明。旧卡上游revision未知；归属核对的固定版本不能冒充卡片来源版本。两个语料包合计2,510卡、5,252块，不覆盖历史全库；原始行字节保留，索引未提供。
- `weights_recovery.zip`：记录BGE-M3、两套Qwen及GenCDSR实验checkpoint的90项资产标识与哈希，含7个小型原始Ollama对象及只读校验器。没有数GB的主权重；GenCDSR本地训练结果尤其不能由上游下载代替。

`release_assets_manifest.json`和`SHA256SUMS.txt`列出附件大小和SHA256。四个ZIP合计3,111,992字节；以发布的实际附件为准。没有上传密钥、Python环境、旧全池向量索引或整台机器备份。

## 下载与恢复边界

可以在一个新的空目录中使用GitHub网页下载，或使用已登录的GitHub CLI：

```text
gh release download checkpoint-p0298-private-data-20260907 --repo haozhengding1628/mathatlas-university --dir mathatlas-private-staging
```

先核对总清单中的附件SHA256，再核对包内文件清单；只向新的暂存目录解压，检查后再配置项目路径。不要覆盖已有原始实验目录，不要自动运行旧脚本，也不要反序列化不可信的`.pt/.pth`文件。

旧P0298任务、答案、配置与封存记录用于审计。历史同源池是467卡/7,741块，全池2,545卡；许可筛选后输入不同。不能用新卡行直接配旧向量矩阵，也不能修改旧封存目录来冒充成功恢复。重新索引或实验须在用户恢复科研后另建目录并记录新输入哈希。

读取gold或条件映射后，对这些条目已不再盲。旧45题/90检索行本来就属于开发集，不能据此宣布独立确认的科研能力增益。已有golden set无需为了分享重复做人审；未来确认集需要独立题目家族和评审权限。

## 尚未迁移

尚未打包主模型权重、训练checkpoint本体、旧索引和运行环境。GTM9的32卡/2,175块与BP1的3卡/314块缺少明确的底层内容再分发证据，继续保留本地；来源许可与模型资产许可分别处理。密钥不写入Git或Release；未来需要时单独安全交付。这不是完整可运行的数据镜像。
