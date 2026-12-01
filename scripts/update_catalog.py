"""Generate the paper browsing pages and English index from index.csv."""

import argparse
import csv
import html
import io
import posixpath
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENUES = ('ICLR', 'ICML', 'NeurIPS')
VENUE_GUIDES = ('papers/README.md', *(f'papers/{venue}/README.md' for venue in VENUES))
# Keep this order for incoming #topic-N links.
TOPICS = {
    '记忆与上下文': ('memory-and-context', 'Memory and context'),
    '安全、隐私与行为监督': ('safety-and-privacy', 'Safety, privacy and oversight'),
    '多智能体协作': ('multi-agent-cooperation', 'Multi-agent cooperation'),
    '具身行动与多模态感知': ('embodied-action', 'Embodied action and multimodal perception'),
    '软件开发与代码智能体': ('software-engineering', 'Software engineering and coding agents'),
    '科研、数学与专业工程': ('scientific-research', 'Scientific research, mathematics and engineering'),
    '网页、桌面与移动操作': ('web-and-desktop', 'Web, desktop and mobile interaction'),
    '人机合作与用户意图': ('human-agent-collaboration', 'Human–agent collaboration and user intent'),
    '搜索与外部证据': ('search-and-evidence', 'Search and external evidence'),
    '训练、适应与泛化': ('training-and-generalization', 'Training, adaptation and generalization'),
    '推理成本与系统实现': ('inference-and-systems', 'Inference costs and systems'),
    '工具、应用与工作流': ('tools-and-workflows', 'Tools, applications and workflows'),
    '规划、决策与行动': ('planning-and-action', 'Planning, decision-making and action'),
    '评测方法与研究设计': ('evaluation-and-study-design', 'Evaluation methods and research design'),
}
FULL_TEXT = '全文精读'
DEPTH = {FULL_TEXT: 'Full text', '摘要阅读': 'Abstract'}
TRACK_EN = {'主轨': 'Main', '立场论文': 'Position Papers', '评测与数据': 'Evaluations & Datasets'}
LETTER_GROUPS = ('a-b', 'c-f', 'g-l', 'm-p', 'q-s', 't-z', 'other')
CONFERENCE_INDEXES = {
    'https://proceedings.iclr.cc/paper_files/paper/2026',
    'https://proceedings.mlr.press/v306/',
    'https://neurips.cc/virtual/2026/loc/sydney/papers.html',
}
TOPIC_CATALOGS = ('catalog.en.md', 'catalog.md')
FULL_TEXT_PAGE = 'catalog/full-text.md'
NAV_MARKER = '<!-- Paper navigation -->'
OLD_FOOTER = '[阅读入口](../../README.zh-CN.md) · [主题目录](../../catalog.md) · [EN home](../../README.md)'


def title_key(row):
    text = unicodedata.normalize('NFKC', row['英文题名']).casefold()
    return ''.join(char for char in text if char.isalnum()), row['论文ID']


def escape_title(title):
    text = html.escape(' '.join(title.split()), quote=False)
    for char in ('\\', '[', ']', '|', '`', '*', '_', '$'):
        text = text.replace(char, '\\' + char)
    return text


def relative_link(name, text, target):
    return f'[{text}]({posixpath.relpath(target, posixpath.dirname(name) or ".")})'


def topic_page(topic):
    slug, _ = TOPICS[topic]
    return f'catalog/topics/{slug}.md'


def title_group(row):
    first = title_key(row)[0][:1]
    return next((group for group in LETTER_GROUPS[:-1] if group[0] <= first <= group[-1]), 'other')


def venue_page(venue, group):
    return f'catalog/venues/{venue}/{group}.md'


def group_label(group):
    if group == 'other':
        return 'Numbers and other characters / 数字及其他字符'
    return group.upper().replace('-', '–')


def markdown(lines):
    return '\n'.join(lines).rstrip() + '\n'


def top_navigation(name):
    items = (
        ('Home', 'README.md'), ('中文首页', 'README.zh-CN.md'),
        ('Topics', 'catalog.en.md'), ('主题', 'catalog.md'),
        ('Venues / 会议', VENUE_GUIDES[0]), ('Full-text notes / 全文阅读笔记', FULL_TEXT_PAGE),
    )
    return ' · '.join(relative_link(name, label, target) for label, target in items if target != name)


def render_topic_catalog(name, by_topic):
    english = name == TOPIC_CATALOGS[0]
    title = 'Browse papers by topic' if english else '按主题浏览论文'
    intro = ('Each topic groups papers by venue. Paper titles link to Chinese summaries.' if english else
             '主题专页按会议分组。点击英文题名即可打开中文总结。')
    lines = [f'# {title}', '', '[EN](catalog.en.md) · [CN](catalog.md)', '', intro, '', top_navigation(name), '']
    for number, (topic, (_, translation)) in enumerate(TOPICS.items(), 1):
        label = translation if english else topic
        count = f'({len(by_topic[topic]):,} papers)' if english else f'（{len(by_topic[topic]):,} 篇）'
        link = relative_link(name, label, topic_page(topic))
        lines.extend([f'<a id="topic-{number}"></a>', '', f'- {link} {count}', ''])
    return markdown(lines)


def paper_table(name, rows, *, full_text_first=False):
    if not rows:
        return ['No papers in this group. / 本组没有论文。', '']
    lines = ['| Paper (Chinese summary) / 论文（中文总结） | Based on / 总结依据 | Official source / 官方来源 |',
             '| --- | --- | --- |']
    ordered = sorted(rows, key=lambda row: (full_text_first and row['阅读深度'] != FULL_TEXT, title_key(row)))
    for row in ordered:
        title = relative_link(name, escape_title(row['英文题名']), row['笔记路径'])
        depth = 'Full text / 全文' if row['阅读深度'] == FULL_TEXT else 'Abstract / 摘要'
        source = row['会议来源']
        label = 'Conference index / 会议目录' if source in CONFERENCE_INDEXES else 'Paper record / 会议记录'
        lines.append(f'| {title} | {depth} | [{label}](<{source}>) |')
    return lines + ['']


def by_venue_page(name, title, rows, intro):
    groups = {venue: [row for row in rows if row['会议'] == venue] for venue in VENUES}
    groups = {venue: papers for venue, papers in groups.items() if papers}
    lines = [f'# {title}', '', intro, '', top_navigation(name), '']
    if groups:
        lines.extend([' · '.join(f'[{venue} ({len(papers):,})](#{venue.lower()})'
                                 for venue, papers in groups.items()), ''])
    for venue, papers in groups.items():
        lines.extend([f'## {venue}', '', *paper_table(name, papers, full_text_first=True)])
    return markdown(lines)


def render_venue_indexes(by_venue):
    name = VENUE_GUIDES[0]
    lines = ['# Browse papers by venue / 按会议浏览论文', '',
             'Choose a venue, then the first letter of the paper title. Each title opens a Chinese summary.', '',
             '先选会议，再按英文题名的首字母查找。每篇题名链接到中文总结。', '', top_navigation(name), '']
    for venue, guide in zip(VENUES, VENUE_GUIDES[1:]):
        lines.append(f'- {relative_link(name, venue, guide)} ({len(by_venue[venue]):,})')
    yield name, markdown(lines)

    for venue, guide in zip(VENUES, VENUE_GUIDES[1:]):
        groups = {group: [] for group in LETTER_GROUPS}
        for row in by_venue[venue]:
            groups[title_group(row)].append(row)
        lines = [f'# {venue} 2026 paper index / 论文题名索引', '',
                 'Browse by English title. Each title links to a Chinese summary.', '',
                 '按英文题名浏览。点击题名可打开中文总结。', '', top_navigation(guide), '']
        for group, rows in groups.items():
            page = venue_page(venue, group)
            label = group_label(group)
            entry = relative_link(guide, label, page) if rows else label
            lines.append(f'- {entry} ({len(rows):,})')
            ranges = ' · '.join(
                f'**{group_label(other)}**' if group == other else
                relative_link(page, group_label(other), venue_page(venue, other))
                for other, other_rows in groups.items() if other_rows
            )
            views = [f'# {venue} 2026 · {label}', '',
                     relative_link(page, 'Venue index / 会议题名索引', guide), '', ranges, '',
                     *paper_table(page, rows)]
            yield page, markdown(views)
        yield guide, markdown(lines)


def render_english_index(rows):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(('paper_id', 'venue', 'track', 'title', 'authors', 'topic', 'subtopic_zh',
                     'reading_depth', 'note_path', 'official_source'))
    for row in rows:
        writer.writerow((row['论文ID'], row['会议'], TRACK_EN[row['赛道']], row['英文题名'], row['作者'],
                         TOPICS[row['主题']][1], row['细分主题'], DEPTH[row['阅读深度']],
                         row['笔记路径'], row['会议来源']))
    return '\ufeff' + output.getvalue()


def render_note_navigation(row):
    name = row['笔记路径']
    body = (ROOT / name).read_text(encoding='utf-8').rstrip()
    before, marker, previous = body.partition('\n\n' + NAV_MARKER + '\n')
    if marker:
        if '\n' in previous:
            raise ValueError(f'{name}: paper navigation must be the final line')
        body = before
    else:
        body = body.removesuffix('\n\n' + OLD_FOOTER)
    links = (
        ('中文首页', 'README.zh-CN.md'), ('EN home', 'README.md'),
        ('所属主题 / Topic', topic_page(row['主题'])),
        (f"{row['会议']} 论文 / papers", f"papers/{row['会议']}/README.md"),
    )
    navigation = ' · '.join(relative_link(name, label, target) for label, target in links)
    return name, markdown([body, '', NAV_MARKER, navigation])


def generated_files(rows):
    topics = defaultdict(list)
    venues = defaultdict(list)
    for row in rows:
        topics[row['主题']].append(row)
        venues[row['会议']].append(row)
    for name in TOPIC_CATALOGS:
        yield name, render_topic_catalog(name, topics)
    for topic, (_, translation) in TOPICS.items():
        name = topic_page(topic)
        yield name, by_venue_page(name, f'{translation} / {topic}', topics[topic],
                                  'Full-text notes appear first within each venue. / 每个会议先列基于全文的总结。')
    full_text = [row for row in rows if row['阅读深度'] == FULL_TEXT]
    yield FULL_TEXT_PAGE, by_venue_page(FULL_TEXT_PAGE, 'Notes based on full texts / 全文阅读笔记', full_text,
                                        f'{len(full_text):,} Chinese summaries based on full texts. / 共 {len(full_text):,} 篇基于全文的中文总结。')
    yield from render_venue_indexes(venues)
    yield 'index.en.csv', render_english_index(rows)
    for row in rows:
        yield render_note_navigation(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Report stale files without changing them.')
    args = parser.parse_args()
    with (ROOT / 'index.csv').open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        if (row['主题'] not in TOPICS or row['阅读深度'] not in DEPTH
                or row['会议'] not in VENUES or row['赛道'] not in TRACK_EN):
            parser.error(f"Unsupported topic, venue, track or reading depth for {row['论文ID']}")
    stale = []
    for name, rendered in generated_files(rows):
        path = ROOT / name
        if path.exists() and path.read_text(encoding='utf-8') == rendered:
            continue
        if args.check:
            stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(rendered, encoding='utf-8')
    if stale:
        preview = ', '.join(stale[:8])
        parser.exit(1, f'{len(stale)} stale files. Run python scripts/update_catalog.py.\n{preview}\n')


if __name__ == '__main__':
    main()
