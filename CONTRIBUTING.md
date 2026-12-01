# Contributing · 参与贡献

If you spot a problem or a missing paper, open an issue in English or Chinese. A link to the paper or note, the proposed change and its evidence are enough. Maintainers can update the larger tables. Pull requests are welcome too.

第一次投稿也可以直接开 issue，中英文均可。贴上论文或笔记链接，说明哪里需要改、依据在哪里即可。大目录和 CSV 可以交给维护者更新。

| Contribution · 类型 | What helps us check it · 便于核对的信息 |
|---|---|
| Correction · 勘误 | Quote the sentence and suggest a replacement. Cite the paper version and table, figure or section. For a score, name the task, model, comparator and denominator where relevant. 引出原句并写明改法。给出论文版本与表、图或章节。涉及分数，请说明任务、模型、对照，以及这个数是按什么统计的。 |
| Missing paper · 补录 | Give the official title, venue, track and acceptance record. Describe the action the system takes, the feedback it uses, or the agent capability the paper trains or evaluates. 请附官方题名、会议、赛道和录用页面，并举出文中智能体的一项决策、反馈，或论文直接训练、评测的能力。 |
| Replication · 复现 | Link the paper and your results. Identify the experiment, code revision, model, task split, budget and scoring rule. Report the authors’ number alongside yours and describe any differences in setup. 请将原文数值和复现数值并列，附结果链接，说明对应实验、代码版本、模型、测试划分、预算和评分口径，以及两次实验条件有何差异。 |
| Translation · 翻译 | Link the source passage. Preserve the metric, units, qualifiers and who made the claim. Attribute claims, limitations, and proposals to their sources. 请附原文段落，保留指标、单位、适用条件，注明发现、局限和提议的来源。 |

Paper summaries document methods, results, and test conditions stated in the cited sources. For position papers, attribute proposals to their authors. Use the `论文总结` heading in each note.

逐篇总结记录引文中的方法、结果和评测条件。立场论文中的提议注明为作者主张。每篇笔记使用“论文总结”作为正文标题。

## Finding and editing a record · 查找与修改记录

Search `题名` in [screening.csv](screening.csv) first. This file covers the conference listings, including excluded papers (`筛选结果` is `初筛排除` or `复核后排除`). Use the existing `论文ID` in an issue or edit. For included papers, [index.csv](index.csv) gives the `笔记路径` and `会议来源`. For example, `icml-deng26l` leads to the [clarification note](papers/ICML/icml-deng26l.md) and its [ICML record](https://proceedings.mlr.press/v306/deng26l.html).

先在筛选表里按题名找对应记录，包括“初筛排除”和“复核后排除”的条目。找到后沿用已有论文 ID。已收录论文还可以从索引的“笔记路径”进入正文，从“会议来源”回查原文。

Official acceptance records · 官方录用记录　[ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2026) · [ICML proceedings](https://proceedings.mlr.press/v306/) · [NeurIPS program](https://neurips.cc/static/virtual/data/neurips-2026-orals-posters.json)

For a wording fix, edit the relevant note. For changes to inclusion, topic, or reading depth, update the [screening log](screening.csv) and [paper index](index.csv) as applicable. Use `摘要阅读` for an abstract-based note or `全文精读` for a full-text note. Use the paper ID as the Markdown filename so readers can link to the note. Sync affected counts and results across the [English README](README.md) and [中文导读](README.zh-CN.md), or the [English report](research-report.en.md) and [中文报告](research-report.md).

改一句笔记通常只需动该篇。收录状态、主题或阅读深度有变时，按需更新筛选记录和论文索引。用“摘要阅读”和“全文精读”标明总结所依据的材料。Markdown 文件名沿用论文 ID，方便读者引用。收录数或引用的研究结果有变时，更新中英文对应的导读或报告。只方便写一种语言时，可在 issue 或 PR 里标出另一处。

## Checking a change · 检查修改

Run `python scripts/update_catalog.py` after editing the index or adding a note. It updates the [topic catalogs](catalog.en.md), [venue catalogs](papers/README.md), [full-text list](catalog/full-text.md), [English CSV](index.en.csv), and note navigation. Then run `python scripts/check_collection.py` and `python scripts/update_catalog.py --check`. These commands use only the Python standard library.

修改索引或新增笔记后，运行 `python scripts/update_catalog.py`，同步主题目录、会议题名目录、全文阅读列表、英文 CSV 和笔记导航。提交前运行上面两项检查。
