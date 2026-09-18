# MathAtlas University

可跨院校复用的本地数学科研辅助核心，首个实验场景是新乌兹别克斯坦大学（NUU），并为南方科技大学（南科大／SUSTech）保留独立配置边界。

数学路由只依据当前问题与数学领域taxonomy，不依据用户姓名、职称或个人画像。身份仅用于访问控制、隔离和配额。

## 私有协作：源码与资料分层

Git源代码树仍仅包含`share_manifest.json`列出的源码、合成测试与配置。用户于2026-09-07追加批准私有共享真实资料；题库、答案、记录及经许可核对的语料改由同一私有仓库的Release附件分层交付，不进入源码历史。模型版本/哈希清单不等于权重备份，密钥未上传。范围和恢复限制见[私有资料](docs/PRIVATE_DATA_RELEASE.md)与[共享边界](docs/SHARING_BOUNDARY.md)。

通用模块及院校适配入口见[院校配置](docs/INSTITUTION_CONFIGURATION.md)，当前进度见[检查点](docs/CHECKPOINT_2026_09_07.md)。NUU和南科大声明性profile均不构成生产授权；南科大的真实数学领域与卡片尚未采集。

## 合成测试

使用Python 3.12，在新虚拟环境安装测试依赖后运行：

```text
python -m pip install -r requirements-test.txt
python -I -B tools/check_share_manifest.py
python -I -B tools/run_share_tests.py
```

测试不需要真实题库、模型、密钥或外部模型服务；HTTP边界测试只使用本机合成接收端。实际嵌入另需`requirements-runtime.txt`及经批准的本地模型和数据资产，不随Git提供。

## 当前核心

- 检索：`retrieval_engine_v1_0.py`，可替换语料/索引、全文/卡片同源选择、问题路由与可选重排。
- 推理：`model_transport_v1_0.py`与`run_generation_v1_1.py`，本地默认、统一生成预算、分阶段计时和可恢复状态。
- 评审：`generation_to_blind_v1_0.py`、`blind_packet_v1_0.py`、`safe_judge_v1_0.py`、`join_blind_judgments_v1_0.py`，显式授权和封存后解盲。
- 分析：`analysis_core_v1_1.py`、D1 matcher与同池重排比较；检索指标不替代数学答案质量。

具体接口见[生成说明](pipelines/experiment_local_v1_0/README_GENERATION_v1_1.md)与[安全盲评说明](pipelines/experiment_local_v1_0/README_SAFE_JUDGING_v1_0.md)。其中原工作区命令不能视作新机器上的一键复现命令：Release只交付已列明的资料，过滤后的语料与历史全池不同，模型/索引仍需独立配置。

以下目录和历史文档描述原完整工作区，不全部包含在共享源码快照中。

本目录是项目控制面和中间工作区。现有 `D:\MathAtlas_LieTheory_KB` 在来源白名单、版本边界与迁移合同冻结前保持只读，不把本项目的评测题、评分结果或研究计划回流到旧卡库。

## 目录约定

- `governance/`：主计划、决策、进展和计划调整记录。
- `manifests/`：人员、领域范围、来源和版本清单。
- `card_sources/`：未来精确白名单授权的数学来源控制面；不得放 benchmark 内容。
- `benchmark_private/`：隐藏题、gold、评分器和模型输出的隔离控制面；不得 feed 卡片抽取。
- `research_planning/`：缺口、开放问题谱系和研究规划；默认不可入卡、不可 embedding。
- `schemas/`：身份化、ACL、卡片和评测记录结构。
- `deployment/`：NUU 迁移与部署合同。

## 当前状态

- 当前版本：`v1.13 / 2026-09-06`；本地实验为主，真人审核和 NUU 正式部署后置。
- 已有 2,545 张实验卡、7,741 个全文块、单模型与多模型阶梯试验、GenCDSR 负结果。实验卡不是生产 Gate B 卡。
- 已复核并修复旧统计、评分与重排入口；本地 7B/14B 重排各90/90完成，nDCG分别0.8010/0.8556。旧45题已是开发集；最低能力提升目标仍未获独立确认。
- 新盲包、无 gold 评审执行器和双评审封存后解盲已通过合成集成测试，仍需真实评审校准；见 `pipelines/experiment_local_v1_0/README_SAFE_JUDGING_v1_0.md`。同源选择视图已物化，统计/机器学习/计算域尚缺，见 `outputs/SOURCE_PARITY_AUDIT_v1_0.md`。
- 目标：`governance/CURRENT_GOAL_v1_13.md`；审查与勘误：`outputs/RESUME_REVIEW_2026_09_06.md`；当前代码入口：`pipelines/experiment_local_v1_0/README_RESUME_v1_1.md`。
- 数学路由只依赖问题与领域配置；身份仅用于访问控制。API 用途按 DR-0132 等明确范围执行，凭据只留执行进程；追加的私有协作者共享授权不等于向外部评审模型发送gold的授权。公开开放问题原题不作为有确定 gold 的准确率测试。
