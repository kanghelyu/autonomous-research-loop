# 院校配置与模块边界

核心代码共享；院校差异由领域资源和运行配置表达。NUU 与南科大不各复制一套检索／模型／评测实现。

| 层 | 当前模块 | 院校差异 |
|---|---|---|
| 语料与索引 | CorpusEngine、source_parity | 独立的有来源卡片、全文、索引与许可记录 |
| 数学路由 | read_domains、router_prompt | 可替换的数学 taxonomy；仅问题驱动 |
| 检索／重排 | retrieval_engine、注入 callbacks | 检索预算与模型配置；不输入用户姓名或身份 |
| 生成 | model_transport、run_generation | 本地 endpoint、模型摘要、预算与 runtime |
| 评审／分析 | blind_packet、safe_judge、join、analysis_core | 独立实验数据、授权范围和预注册方案 |
| 院校与身份 | institutions profiles | 声明性事实／ACL边界，非数学评分特征 |

现有院校profile是声明性合同，**生成器不读取profile，也没有`--institution-profile`参数**。
当前实际接口为：`--root`、`--encoder-dir`、`--config`、`--tasks`、`--taxonomy`、`--selection-view`、`--output-dir`。
各院校使用独立数据与输出根；不能把切换profile文件说成已切换语料。

NUU已有本地实验语料，但未随GitHub共享。南科大新增profile为空态：无人员信息、无继承NUU的祖先绑定、无已接受领域、硬件或运行事实。尚未调研或采集南科大来源，不声称覆盖已完成。

恢复科研后，南科大适配顺序为：公开领域范围→来源与许可→独立卡片/全文资源→可替换taxonomy→索引→独立开发评测。
数学路由只看问题；身份只承担ACL/隐私隔离/配额。不要将NUU taxonomy复制后改名并声称南科大已覆盖。

`test_institution_portability_v0_1.py`验证三个profile、南科大空态以及改变院校标识不影响相同数学taxonomy的投影。该测试不证明南科大真实领域覆盖、完整taxonomy语义校验或生产准入。

通用profile校验使用`validate_bytes/validate_profile`；旧validator固定CLI仅是历史两个文件的核验入口。正式runtime、联网权限、身份ACL和部署验收仍是后续事项。
