"""Build both human-readable paper catalogs from index.csv. No dependencies."""

import argparse
import csv
import html
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Keep the order stable so existing links to topic-1, topic-2, etc. keep working.
TOPICS = {
    '记忆与上下文': 'Memory and context',
    '安全、隐私与行为监督': 'Safety, privacy and oversight',
    '多智能体协作': 'Multi-agent cooperation',
    '具身行动与多模态感知': 'Embodied action and multimodal perception',
    '软件开发与代码智能体': 'Software engineering and coding agents',
    '科研、数学与专业工程': 'Scientific research, mathematics and engineering',
    '网页、桌面与移动操作': 'Web, desktop and mobile interaction',
    '人机合作与用户意图': 'Human–agent collaboration and user intent',
    '搜索与外部证据': 'Search and external evidence',
    '训练、适应与泛化': 'Training, adaptation and generalization',
    '推理成本与系统实现': 'Inference costs and systems',
    '工具、应用与工作流': 'Tools, applications and workflows',
    '规划、决策与行动': 'Planning, decision-making and action',
    '评测方法与研究设计': 'Evaluation methods and research design',
}
DEPTH = {'全文精读': 'Full text', '摘要阅读': 'Abstract'}


def title_key(row):
    title = unicodedata.normalize('NFKC', row['英文题名']).casefold()
    return row['阅读深度'] != '全文精读', row['会议'], ''.join(c for c in title if c.isalnum())


def escape_title(title):
    text = html.escape(' '.join(title.split()), quote=False)
    for char in ('\\', '[', ']', '|'):
        text = text.replace(char, '\\' + char)
    return text


def render_catalog(groups, english):
    if english:
        title = 'Paper catalog'
        intro = ('Each title links to a Chinese note with a conference source. Full-text readings appear first '
                 'in each topic, followed by abstract readings, sorted by venue and paper title.')
        nav = '[Home](README.md) · [Research report](research-report.en.md) · [Filterable index](index.csv)'
        header = '| Venue | Reading depth | Paper |'
    else:
        title = '逐篇阅读目录'
        intro = '每篇标题链接到中文笔记及会议来源。各主题先列全文精读，再列摘要阅读，组内按会议和论文题名排序。'
        nav = '[阅读入口](README.zh-CN.md) · [综合报告](research-report.md) · [可筛选索引](index.csv)'
        header = '| 会议 | 阅读深度 | 论文 |'
    contents = [f'# {title}', '', '[EN](catalog.en.md) · [CN](catalog.md)', '', intro, '', nav, '']
    sections = []
    for number, (topic, translation) in enumerate(TOPICS.items(), 1):
        rows = sorted(groups[topic], key=title_key)
        label = translation if english else topic
        count = f' ({len(rows):,} papers)' if english else f'（{len(rows):,} 篇）'
        contents.append(f'- [{label}](#topic-{number}){count}')
        sections.extend(['', f'<a id="topic-{number}"></a>', '', f'## {label}', '', header, '|---|---|---|'])
        for row in rows:
            depth = row['阅读深度']
            if english:
                depth = DEPTH[depth]
            link = f"[{escape_title(row['英文题名'])}]({row['笔记路径']})"
            sections.append(f"| {row['会议']} | {depth} | {link} |")
    return '\n'.join(contents + sections) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Report stale catalogs without changing files.')
    args = parser.parse_args()
    groups = defaultdict(list)
    with (ROOT / 'index.csv').open(encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            if row['主题'] not in TOPICS or row['阅读深度'] not in DEPTH:
                parser.error(f"Unsupported topic or reading depth for {row['论文ID']}")
            groups[row['主题']].append(row)
    stale = []
    for name, english in [('catalog.md', False), ('catalog.en.md', True)]:
        path = ROOT / name
        rendered = render_catalog(groups, english)
        if not path.exists() or path.read_text(encoding='utf-8') != rendered:
            if args.check:
                stale.append(name)
            else:
                path.write_text(rendered, encoding='utf-8')
    if stale:
        parser.exit(1, 'Regenerate with python scripts/update_catalog.py: ' + ', '.join(stale) + '\n')


if __name__ == '__main__':
    main()
