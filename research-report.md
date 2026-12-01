# 2026 年 ICLR、ICML、NeurIPS 的 Agentic AI 研究汇总

[EN](research-report.en.md) · [CN](research-report.md)

资料截至 2026 年 11 月 30 日。文集筛查 20,904 条会议记录，纳入 2,210 篇论文，其中 42 篇笔记依据全文，2,168 篇依据公开摘要。下文按任务类型汇总部分论文所用的评测、对照与报告结果。各段注明相应的图表或章节，计分范围随论文而异。[纳入标准与赛道统计](README.zh-CN.md) · [逐篇目录](catalog.md)

## 工具使用和工作流验收

**企业应用。** EnterpriseOps-Gym 包含 1,150 项工作任务，使用 SQL 检查最终状态。定稿表 2 中，在预先给出相关工具的设置下，Claude Opus 4.5 的平均完成率为 37.4%。SCUBA 依据 Salesforce 用户访谈构造 60 类模板和 300 个任务实例，分别记录里程碑与整题完成。表 3 的零样本结果中，采用浏览器接口的 GPT-5 平均里程碑分数为 0.73，整题成功率为 51.33%。[EnterpriseOps-Gym，表 2](papers/ICML/icml-malay26a.md) · [SCUBA，表 1、3](papers/ICLR/iclr-29c8c615b3187ee995029284702d3f43.md)

**软件修复。** SWE-ABS 用补充测试复评三十个系统在 SWE-bench Verified 上原已通过的 11,041 个补丁。修订后有 2,184 个补丁未通过，约占 19.78%。原榜首的分数从 78.80% 降到 62.20%，排名变为第五。作者在第 4.4.1 节记录了对过度依赖参考实现的测试所作的修正。[SWE-ABS，表 1、2 与第 4.4.1 节](papers/ICML/icml-yu26b.md)

**部署调查。** *Measuring Agents in Production* 记录了 2025 年 4 月至 11 月的访谈和问卷。在回答自主步数问题的 60 个系统中，41 个在人工介入前执行至多 10 步。评价方式题允许多选，31 位回答者中有 23 位报告使用人工评估，16 位报告使用模型评估。[Measuring Agents in Production，图 7a、8](papers/ICML/icml-pan26a.md)

## 用户澄清和停止条件

AppWorld-UL 的 516 个任务在有状态应用中设置澄清、确认或协商。按附录表 5，GPT-5.5 代码智能体正常交互时的 I-TGC 为 41.8%，预先提供全部用户知识时为 78.1%。用户无法提供信息的条件使用 TGC，报告值为 12.8%。AgentAbstain 在 42 个可执行环境中构造 263 对任务，每对含应执行与应停止的版本。表 8 中，Gemini 3.1 Pro 和 Claude Opus 4.7 的配对正确率为 59.5% 和 59.4%。[AppWorld-UL，附录表 5](papers/ICML/icml-chen26eg.md) · [AgentAbstain，表 8](papers/NeurIPS/neurips-Iee7eL6QV0.md)

## 记忆与跨会话评测

MemoryArena 的渐进式网页检索任务中，GPT-5.1-mini 使用长上下文和 BM25 时，整组成功率分别为 6% 和 28%。旅行规划任务的两种设置均为 0%。附录 C.3 进一步向长上下文设置提供正确的历史结果和模型整理的步骤，旅行规划整组成功率提高 5 个百分点。MEME 使用两个领域的依赖关系图，评估事实变化经过关联传播后的回答准确率。v3 表 2 中，基于 GPT-4.1-mini 的六种记忆系统在精确回忆、级联变化和关联缺失题上的平均准确率分别为 62%、3% 和 2%。[MemoryArena，表 2、3 与附录表 8](papers/ICML/icml-he26am.md) · [MEME v3，表 2](papers/NeurIPS/neurips-x8PWJGhSCu.md)

## 强化学习与多智能体编排

AgentGym-RL 在深度检索任务上为 7B 基座、常规多轮训练和分阶段训练报告了 18.8、34.0、38.3 分。另一项 ICML 研究中，Qwen2.5-7B-Instruct 在 BabyAI 训练后，该环境的得分从 67.00 升至 88.79，另外四个环境的平均得分相对基座下降 3.23 分。[AgentGym-RL，表 1](papers/ICLR/iclr-1571ce1ff735be4551db50887043726e.md) · [强化微调泛化研究，表 3](papers/ICML/icml-xi26b.md)

GAIA 上，使用 Gemini-3-Flash 的 AOrchestra 与 OpenHands 的 pass@1 分别为 80.00% 和 66.06%。成本表比较了 AOrchestra 和相同底座的 ReAct，两者平均每题分别为 0.79 和 0.070 美元。TravelPlanner 的另一组实验固定任务划分及总步数上限，比较共享历史和压缩交接。Qwen3.5-27B 的跨阶段硬约束宏通过率分别为 48.9% 和 25.6%，GPT-4o-mini 分别为 1.1% 和 17.2%。[AOrchestra，表 1、3](papers/ICML/icml-ruan26e.md) · [多智能体信息交接研究，附录表 6](papers/NeurIPS/neurips-ISYF5z5nK8.md)

## 时间限制、隐私与具身操作

Gaia2 的时间子集在正常时钟下，以及在模型生成期间暂停时钟的条件下，分别测得 GPT-5（high）的 pass@1 为 0.0% 和 34.4%。MINIM 在增强 WebArena 的 662 个变体上评估单次界面的信息披露。不相关敏感信息泄露指标从只按必要性筛选时的 0.2032 变为 0.1010，任务所需可交互控件的召回率为 0.9931。[Gaia2，图 8](papers/ICLR/iclr-c26a67e0470774df98c12480ec5d2d7b.md) · [MINIM，表 1](papers/ICML/icml-yu26bq.md)

一项 ICML 研究在泡茶和插入充电插头两项真机任务中比较操作故障诊断。基础策略的成功率为 30%，人工干预条件为 65%。GPT-5.2 配置的故障召回率为 85.71%，误报率为 75.68%，任务成功率为 0%。[Can VLMs Diagnose and Recover from VLA Manipulation Faults?，表 3](papers/ICML/icml-yan26r.md)

## 科研工作流与验证方法

**形式数学。** Numina-Lean-Agent 从既有的 Lean 形式化题面出发，为 Putnam 2025 的 12 道题生成了可由 Lean 核验的证明。论文表 2 报告 A5 的预算约 1,000 美元，用时 2,040 分钟。第 5 节的 Brascamp–Lieb 定理形式化案例由数学家给定目标和审查蓝图。[Numina-Lean-Agent，表 1、2 与第 5 节](papers/ICML/icml-liu26gp.md)

**材料模拟。** MADE 在每回合 50 次代理能量查询的预算下比较候选搜索策略。金属间化合物实验中，语言模型统筹策略与固定筛选流程得到符合稳定或亚稳定、独特且新颖判据的候选比例约为 40% 和 39%。判据使用计算评分，论文未报告实验室验证。[MADE，表 1 与第 4 节](papers/ICML/icml-malik26a.md)

**三维渲染。** SplatLab 报告了 16 次运行和 198 个实验分支。表 1 中，星云场景相对基础版 3DGS 的 PSNR 由 32.58 dB 变为 36.36 dB，Mip-NeRF 360 上相对 FastGS 由 29.12 dB 变为 29.69 dB。两项使用各自的场景与基线。[SplatLab，表 1 与第 4 节](papers/NeurIPS/neurips-mptCBNtiEN.md)
