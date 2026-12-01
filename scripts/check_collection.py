"""Check the collection from a local checkout, using only the standard library."""

import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

from update_catalog import (
    DEPTH, FULL_TEXT, FULL_TEXT_PAGE, LETTER_GROUPS, TOPIC_CATALOGS, TOPICS, TRACK_EN,
    VENUES, VENUE_GUIDES, title_group, topic_page, venue_page,
)


ROOT = Path(__file__).resolve().parents[1]
DEPTHS = set(DEPTH)
EXCLUDED = {"初筛排除", "复核后排除"}
DEST = r'(?:<([^>\n]+)>|((?:\\.|[^()\s\\]|\([^()\s]*\))+))'
LINK = re.compile(r'(?:\]\(\s*|^ {0,3}\[[^]\n]+\]:[ \t]*)' + DEST, re.MULTILINE)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(name, columns):
    records = {}
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        require(len(headers) == len(set(headers)) and set(columns) <= set(headers),
                f"{name}: required columns are {', '.join(columns)}")
        for row in reader:
            where = f"{name}:{reader.line_num}"
            require(None not in row and all((row[k] or "").strip() for k in columns),
                    f"{where}: empty required field or incorrect column count")
            paper = row["论文ID"]
            require(paper not in records, f"{where}: duplicate paper ID {paper}")
            url = urlsplit(row["会议来源"])
            require(url.scheme in {"https", "http"} and url.netloc, f"{where}: invalid source URL")
            records[paper] = row
    require(records, f"{name}: no records")
    return records


def same_members(actual, expected, description):
    for label, difference in (("missing", expected - actual), ("unexpected", actual - expected)):
        if difference:
            raise ValueError(f"{description}: {label} {min(difference)}")


def check_records(screen, index):
    included = set()
    counts = defaultdict(Counter)
    for paper, row in screen.items():
        status = row["筛选结果"]
        require(status in DEPTHS | EXCLUDED, f"screening.csv: unknown status for {paper}: {status}")
        counts[row["会议"], row["赛道"]][status] += 1
        if status in DEPTHS:
            included.add(paper)
    same_members(set(index), included, "index.csv vs. included screening rows")
    paths = set()
    fields = {"会议": "会议", "赛道": "赛道", "英文题名": "题名", "阅读深度": "筛选结果", "会议来源": "会议来源"}
    for paper, row in index.items():
        for field, other in fields.items():
            require(row[field] == screen[paper][other], f"{paper}: {field} differs between CSVs")
        path = Path("papers", row["会议"], paper + ".md")
        require(path.as_posix() == row["笔记路径"] and path.parent.parent == Path("papers")
                and (ROOT / path).resolve().is_relative_to(ROOT / "papers"),
                f"{paper}: expected a note in papers/<conference>/<paper ID>.md")
        paths.add(path)
        note = (ROOT / path).read_text(encoding="utf-8")
        headings = re.findall(r"^#{1,6} .+$", note, re.MULTILINE)
        require(headings == ["# " + row["英文题名"], "## 论文总结"],
                f"{path}: expected the paper title and a single summary section")
        require(not re.search(r"^\*\*(?:思考|我的判断)", note, re.MULTILINE),
                f"{path}: remove the personal reflection before publishing")
    on_disk = {p.relative_to(ROOT) for p in (ROOT / "papers").rglob("*.md")}
    guides = {Path(name) for name in VENUE_GUIDES}
    same_members(on_disk, paths | guides, "paper notes and guides on disk")
    return counts, paths


def check_coverage(name, body, counts):
    expected = {}
    total = Counter()
    english = name == "README.md"
    for (venue, track), statuses in counts.items():
        expected[venue, TRACK_EN.get(track, track) if english else track] = statuses
        total.update(statuses)
    expected["Total" if english else "合计", ""] = total
    found = set()
    for line in body.splitlines():
        cells = [part.strip().strip("*") for part in line.strip().strip("|").split("|")]
        if len(cells) != 6 or not line.startswith("|") or not re.match(r"\d", cells[2]):
            continue
        key = tuple(cells[:2])
        require(key in expected and key not in found, f"{name}: unexpected coverage row {key}")
        found.add(key)
        statuses = expected[key]
        abstract, full = statuses["摘要阅读"], statuses["全文精读"]
        values = [int(cell.replace(",", "")) for cell in cells[2:]]
        require(values == [sum(statuses.values()), abstract + full, abstract, full],
                f"{name}: stale coverage totals for {' '.join(key).strip()}")
    same_members(found, set(expected), f"{name} coverage table")


def local_links(body):
    # Both inline Markdown links and reference definitions can name local files.
    for angled, bare in LINK.findall(body):
        url = urlsplit(angled or bare)
        if not (url.scheme or url.netloc):
            yield unquote(url.path).lstrip("/"), unquote(url.fragment)


@lru_cache(maxsize=None)
def anchors(path):
    body = path.read_text(encoding="utf-8")
    ids = set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', body, re.I))
    for heading in re.findall(r"^#{1,6}[ \t]+(.+)$", body, re.M):
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading).strip().lower()
        slug = "".join(c for c in heading if c in {"-", "_"} or
                       not unicodedata.category(c).startswith(("P", "S"))).replace(" ", "-")
        candidate = slug
        suffix = 0
        while candidate in ids:
            suffix += 1
            candidate = f"{slug}-{suffix}"
        ids.add(candidate)
    return ids


def check_local_links(name, body):
    directory = (ROOT / name).parent
    targets = Counter()
    for link, fragment in local_links(body):
        target = (directory / link).resolve() if link else ROOT / name
        require(target.is_relative_to(ROOT) and target.exists(), f"{name}: broken link to {link}")
        if fragment and target.suffix == ".md":
            require(fragment in anchors(target), f"{name}: broken anchor {link}#{fragment}")
        targets[target.relative_to(ROOT)] += 1
    return targets


def check_documents(paths, counts, index):
    for english, chinese in (("README.md", "README.zh-CN.md"),
                             ("research-report.en.md", "research-report.md"), TOPIC_CATALOGS):
        for name, partner in ((english, chinese), (chinese, english)):
            body = (ROOT / name).read_text(encoding="utf-8")
            switch = r"CN|ZH(?:-CN)?|中文|简体中文" if name == english else r"EN|English"
            require(re.search(r"\[(?:" + switch + r")\]\((?:\./)?" + re.escape(partner) + r"\)",
                              body, re.IGNORECASE), f"{name}: missing language switch to {partner}")
            targets = check_local_links(name, body)
            if name.startswith("README"):
                check_coverage(name, body, counts)
                csv_path = 'index.en.csv' if name == english else 'index.csv'
                for entry in (csv_path, VENUE_GUIDES[0], FULL_TEXT_PAGE):
                    require(targets[Path(entry)], f"{name}: missing browsing entry {entry}")
            if name in TOPIC_CATALOGS:
                for number, topic in enumerate(TOPICS, 1):
                    require(f"topic-{number}" in anchors(ROOT / name), f"{name}: missing anchor topic-{number}")
                    require(targets[Path(topic_page(topic))] == 1, f"{name}: expected one entry for {topic}")

    pages = defaultdict(list)
    for row in index.values():
        path = Path(row['笔记路径'])
        pages[topic_page(row['主题'])].append(path)
        pages[venue_page(row['会议'], title_group(row))].append(path)
        if row['阅读深度'] == FULL_TEXT:
            pages[FULL_TEXT_PAGE].append(path)
    for name in (FULL_TEXT_PAGE, *(topic_page(topic) for topic in TOPICS)):
        pages.setdefault(name, [])

    hub = check_local_links(VENUE_GUIDES[0], (ROOT / VENUE_GUIDES[0]).read_text(encoding='utf-8'))
    for venue, guide in zip(VENUES, VENUE_GUIDES[1:]):
        require(hub[Path(guide)] == 1, f"Missing venue guide for {venue}")
        targets = check_local_links(guide, (ROOT / guide).read_text(encoding='utf-8'))
        for group in LETTER_GROUPS:
            page = venue_page(venue, group)
            require(targets[Path(page)] == int(page in pages), f"{guide}: unexpected links to {page}")
            pages.setdefault(page, [])

    for name, expected in pages.items():
        targets = check_local_links(name, (ROOT / name).read_text(encoding='utf-8'))
        notes = Counter({p: count for p, count in targets.items() if p in paths})
        same_members(notes, Counter(expected), f"{name} note links vs. index.csv")

    for name in ('CONTRIBUTING.md', *paths):
        check_local_links(name, (ROOT / name).read_text(encoding='utf-8'))


def main():
    screen = read_csv("screening.csv", "会议 赛道 论文ID 题名 筛选结果 会议来源".split())
    index = read_csv("index.csv", "论文ID 会议 赛道 英文题名 作者 主题 细分主题 阅读深度 笔记路径 会议来源".split())
    counts, paths = check_records(screen, index)
    check_documents(paths, counts, index)
    print(f"Verified {len(screen):,} screening records and {len(index):,} indexed papers and notes.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, csv.Error) as error:
        sys.exit(f"Collection check failed: {error}")
