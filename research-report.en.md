# Agentic AI at ICLR, ICML and NeurIPS 2026

[EN](research-report.en.md) · [CN](research-report.md)

The November 30, 2026 snapshot covers 20,904 conference records and includes 2,210 papers. The collection contains 42 summaries based on full texts and 2,168 based on public abstracts. This report groups a subset of the papers by task and records their evaluation settings, comparisons, and reported results. Each section points to the corresponding figures, tables, or sections. Scoring criteria vary by study. [Inclusion criteria and track counts](README.md) · [Paper catalog](catalog.en.md)

## Tool use and workflow evaluation

**Enterprise applications.** EnterpriseOps-Gym contains 1,150 work tasks and uses SQL to check the final state. In Table 2 of the published paper, Claude Opus 4.5 completed 37.4% of tasks on average when given the relevant tools in advance. SCUBA uses interviews with Salesforce users to construct 60 templates and 300 task instances. It records intermediate milestones and end-to-end completion separately. Under the zero-shot setup in Table 3, GPT-5 with the browser interface recorded a mean milestone score of 0.73 and a task success rate of 51.33%. [EnterpriseOps-Gym, Table 2](papers/ICML/icml-malay26a.md) · [SCUBA, Tables 1 and 3](papers/ICLR/iclr-29c8c615b3187ee995029284702d3f43.md)

**Software repair.** SWE-ABS used additional tests to re-evaluate 11,041 previously passing patches submitted by 30 systems on SWE-bench Verified. Of those patches, 2,184 (19.78%) failed the revised tests. The original leader’s score dropped from 78.80% to 62.20%, placing it fifth. Section 4.4.1 describes how the authors revised tests that relied too heavily on the reference implementation. [SWE-ABS, Tables 1 and 2 and §4.4.1](papers/ICML/icml-yu26b.md)

**Deployment survey.** *Measuring Agents in Production* reports interviews and survey results collected between April and November 2025. Of the 60 systems whose respondents answered the question on autonomous steps, 41 took at most 10 steps before human intervention. Of the 31 respondents who answered the evaluation question, which allowed multiple selections, 23 reported using human evaluation and 16 reported using model-based evaluation. [Measuring Agents in Production, Figures 7a and 8](papers/ICML/icml-pan26a.md)

## User clarification and stopping conditions

AppWorld-UL includes 516 tasks in stateful applications that involve clarification, confirmation, or negotiation. In Appendix Table 5, a GPT-5.5 coding agent scored 41.8% on I-TGC under normal interaction and 78.1% when given all user knowledge in advance. The hidden-knowledge condition uses TGC and reports 12.8%. AgentAbstain constructs 263 pairs in 42 executable environments, each with a version that calls for action and one that calls for abstention. In Table 8, Gemini 3.1 Pro and Claude Opus 4.7 scored 59.5% and 59.4% on the paired metric. [AppWorld-UL, Appendix Table 5](papers/ICML/icml-chen26eg.md) · [AgentAbstain, Table 8](papers/NeurIPS/neurips-Iee7eL6QV0.md)

## Memory and cross-session evaluation

In MemoryArena’s progressive web retrieval tasks, GPT-5.1-mini achieved full-sequence success rates of 6% with long context and 28% with BM25. Both configurations scored 0% on travel planning. In Appendix C.3, providing the long-context configuration with correct earlier results and model-generated steps raised the travel planning success rate by 5 percentage points. MEME uses dependency graphs from two domains to evaluate how memory systems handle changes that affect related facts. In Table 2 of version 3, six GPT-4.1-mini-based systems averaged 62% on exact recall, 3% on cascading updates, and 2% on questions involving missing dependencies. [MemoryArena, Tables 2 and 3 and Appendix Table 8](papers/ICML/icml-he26am.md) · [MEME v3, Table 2](papers/NeurIPS/neurips-x8PWJGhSCu.md)

## Reinforcement learning and multi-agent orchestration

AgentGym-RL reports deep-search scores of 18.8 for the 7B base model, 34.0 after standard multi-turn training, and 38.3 after staged training. In a separate ICML study, training Qwen2.5-7B-Instruct on BabyAI raised its score from 67.00 to 88.79 in that environment. Its average score across the other four environments was 3.23 points below the base model. [AgentGym-RL, Table 1](papers/ICLR/iclr-1571ce1ff735be4551db50887043726e.md) · [Reinforcement fine-tuning and generalization, Table 3](papers/ICML/icml-xi26b.md)

On GAIA, AOrchestra and OpenHands recorded pass@1 rates of 80.00% and 66.06%, respectively, using Gemini-3-Flash. The cost table compares AOrchestra with ReAct using the same base model at $0.79 and $0.070 per question, respectively. A separate TravelPlanner experiment fixed task allocation and the total step budget when comparing shared history with compressed handoffs. Qwen3.5-27B’s macro pass rates on cross-stage hard constraints were 48.9% and 25.6%, respectively. The corresponding GPT-4o-mini rates were 1.1% and 17.2%. [AOrchestra, Tables 1 and 3](papers/ICML/icml-ruan26e.md) · [Multi-agent information handoffs, Appendix Table 6](papers/NeurIPS/neurips-ISYF5z5nK8.md)

## Time limits, privacy, and embodied action

On the Gaia2 time-sensitive subset, GPT-5 (high) achieved a pass@1 rate of 0.0% with the normal clock and 34.4% when the clock was paused during model generation. MINIM evaluates disclosure from individual interface views on 662 augmented WebArena variants. Its task-irrelevant sensitive leakage score was 0.1010, compared with 0.2032 for a task-necessity baseline. Recall for task-required interactive controls was 0.9931. [Gaia2, Figure 8](papers/ICLR/iclr-c26a67e0470774df98c12480ec5d2d7b.md) · [MINIM, Table 1](papers/ICML/icml-yu26bq.md)

An ICML study evaluated failure diagnosis on a physical robot performing two tasks, making tea and inserting a charging plug. The base policy achieved a 30% success rate, which rose to 65% with human intervention. The GPT-5.2 configuration reported 85.71% fault recall, a 75.68% false-positive rate, and 0% task success. [Can VLMs Diagnose and Recover from VLA Manipulation Faults?, Table 3](papers/ICML/icml-yan26r.md)

## Research workflows and verification

**Formal mathematics.** Starting from existing Lean statements, Numina-Lean-Agent produced Lean-checkable proofs for all 12 problems in the 2025 Putnam competition. Table 2 reports a budget of about $1,000 for problem A5 and a runtime of 2,040 minutes. In the Brascamp–Lieb formalization case in Section 5, a mathematician specified the objective and reviewed the blueprint. [Numina-Lean-Agent, Tables 1 and 2 and §5](papers/ICML/icml-liu26gp.md)

**Materials simulation.** MADE compares candidate search strategies with a budget of 50 surrogate energy queries per episode. In the intermetallics experiment, the language-model orchestration and fixed screening systems returned about 40% and 39% candidates, respectively, that met the criteria for stability or metastability, uniqueness, and novelty. These criteria relied on computational scoring. The paper reports no laboratory validation. [MADE, Table 1 and §4](papers/ICML/icml-malik26a.md)

**3D rendering.** SplatLab reports 16 runs covering 198 experimental branches. In Table 1, PSNR went from 32.58 to 36.36 dB against standard 3DGS on a nebula scene, and from 29.12 to 29.69 dB against FastGS on Mip-NeRF 360. The two comparisons use different scenes and baselines. [SplatLab, Table 1 and §4](papers/NeurIPS/neurips-mptCBNtiEN.md)
