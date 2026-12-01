# Does Reinforcement Fine-Tuning Improve Generalization of LLM Agents? An Empirical Study

ICML 2026 · 主会 · 全文精读，PMLR 定稿。[会议记录及全文](https://proceedings.mlr.press/v306/xi26b.html)

作者：Zhiheng Xi, Xin Guo, Jiaqi Liu, Jiazheng Zhang, Yutao Fan, Zhihao Zhang, Shichun Liu, Mingxu Chai, Xiaowei Shi, Yitao Zhai, Xunliang Cai, Tao Gui, Qi Zhang, Xuanjing Huang

## 论文总结

论文在 WebShop、SearchQA、TextCraft、ALFWorld 和 BabyAI 中分别测试同环境难度变化、跨环境迁移和顺序学习。表 3 中，Qwen2.5-7B-Instruct 在 WebShop 训练后，本环境得分由 28.59 升至 86.50，其余四个环境平均相对基座提高 4.75 分。在 BabyAI 训练后，本环境由 67.00 升至 88.79，其他环境平均下降 3.23 分，其中 WebShop 由 28.59 降到 10.25。

<!-- Paper navigation -->
[中文首页](../../README.zh-CN.md) · [EN home](../../README.md) · [所属主题 / Topic](../../catalog/topics/training-and-generalization.md) · [ICML 论文 / papers](README.md)
