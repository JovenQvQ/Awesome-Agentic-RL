"""Render the reading list, venue index and bibliographies from papers.csv offline."""
import argparse
import csv
import re
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TABLE = re.compile(r"<!-- papers: ([^\n]+?) -->\n.*?<!-- /papers -->", re.DOTALL)
COUNT = re.compile(r"<!-- count -->.*?<!-- /count -->")
FIELDS = ("key", "section", "title", "authors", "venue", "year", "paper", "alternate",
          "resource", "resource_url", "note", "publication", "doi", "volume", "number", "pages")
CONFERENCES = {
    "AAAI", "AAMAS", "ACL", "AISTATS", "COLM", "CVPR", "EACL", "EMNLP", "ICCV", "ICLR",
    "ICML", "IJCAI", "KDD", "KDD Applied Data Science", "NAACL", "NeurIPS",
    "NeurIPS Datasets and Benchmarks", "SIGIR", "WWW",
}
JOURNALS = {
    "ACM Computing Surveys", "AI Open", "Artificial Intelligence Review", "IEEE TNNLS",
    "JAAMAS", "Swarm and Evolutionary Computation", "TMLR",
}
SURVEY_VENUES = CONFERENCES | JOURNALS | {
    "AACL-IJCNLP", "ACL Findings", "EMNLP Findings", "IJCAI Survey Track",
}
TRACKS = ("Findings", "Survey Track", "Datasets and Benchmarks", "Applied Data Science")
MARL_SECTIONS = {
    "Surveys on multi-agent learning", "Cooperative agents", "Team training and credit assignment",
    "Routing and communication", "Debate and verification", "Teams using tools",
    "Negotiation and social reasoning", "Strategic interaction and self-play",
    "Policy updates and team credit", "Roles and communication",
    "Coordination with unfamiliar partners", "Multi-agent environments",
}
# These studies are filed under proof assistants and transfer, respectively.
MARL_CROSS_REFERENCES = {"xin2026bfsprover", "yu2026simulator"}


def multi_agent_papers(rows):
    return [row for row in rows if row["section"] in MARL_SECTIONS or row["key"] in MARL_CROSS_REFERENCES]


def survey(row):
    return row["section"].startswith("Surveys ")


def venue_track(row):
    venue = row["venue"]
    for track in TRACKS:
        if venue.endswith(" " + track):
            return venue[:-(len(track) + 1)], track
    return venue, ""


def venue_label(row):
    venue, track = venue_track(row)
    return f"{venue} {row['year']}" + (f" ({track})" if track else "")


def read_catalogue(source):
    reader = csv.DictReader(source)
    # Check before mapping values to names. A repeated header would hide a field.
    if tuple(reader.fieldnames or ()) != FIELDS:
        raise ValueError("papers.csv line 1 — check the CSV header for missing, repeated or reordered fields")
    rows = list(reader)
    validate(rows)
    return rows


def validate(rows):
    seen = defaultdict(set)
    if not rows:
        raise ValueError("papers.csv has no records")
    last_section = None
    for i, row in enumerate(rows, start=2):
        def require(condition, message):
            if not condition:
                raise ValueError(f"papers.csv line {i} — {message}")

        require(tuple(row) == FIELDS and None not in row.values(), "check the CSV header and column count")
        require(all(value == value.strip() for value in row.values()), "leading or trailing whitespace")
        require(not any(re.search(r"[\r\n\t{}\\]", s) for s in row.values()),
                "use plain text without line breaks, tabs, braces or backslashes")
        for field in ("key", "title", "section", "authors", "year", "venue", "paper", "note", "publication"):
            require(row[field].strip(), f"missing {field}")
        require(re.fullmatch(r"[a-z0-9]+", row["key"]), "use a lowercase alphanumeric key")
        require(re.fullmatch(r"20\d\d", row["year"]), "expected a four-digit year")
        require(row["venue"] in SURVEY_VENUES, "unknown venue, check the spelling and venue sets")
        require(survey(row) or row["venue"] in CONFERENCES, "research entries need a conference venue")
        names = row["authors"].split(" and ")
        require(all(name and name == name.strip() and name.count(",") <= 1
                    and all(part.strip() for part in name.split(",")) for name in names)
                and not re.search(r"(^and | and$| and and |;)", row["authors"]),
                "check the author names and separate them with ' and '")
        if row["pages"].startswith("Article "):
            require(row["venue"] in JOURNALS and re.fullmatch(r"Article [0-9]+", row["pages"]),
                    "expected a journal article number")
        elif row["pages"]:
            pages = re.fullmatch(r"(\d+)(?:[-–](\d+))?", row["pages"])
            require(pages and (not pages[2] or int(pages[1]) <= int(pages[2])), "invalid page range")
        if row["section"] != last_section:
            last_section = row["section"]
            require(last_section not in seen["section"], "keep a section's entries together")
            seen["section"].add(last_section)
        if row["doi"]:
            require(re.fullmatch(r"10\.\d{4,9}/\S+", row["doi"]), "use a DOI without its URL prefix")
        require(bool(row["resource"]) == bool(row["resource_url"]), "incomplete resource link")
        for field in ("paper", "alternate", "resource_url"):
            url = row[field]
            if url:
                parts = urlsplit(url)
                require(parts.scheme == "https" and parts.hostname and parts.username is None
                        and not re.search(r"[\s()|<>]", url),
                        f"invalid {field} URL")
        paper = urlsplit(row["paper"])
        require(paper.hostname != "arxiv.org" and not paper.hostname.endswith(".arxiv.org"),
                "use the publication as the primary link")
        if paper.hostname == "doi.org":
            require(paper.path[1:].casefold() == row["doi"].casefold(), "DOI and publication URL differ")
        elif paper.hostname == "aclanthology.org" and row["doi"]:
            # Both v1/<id> and <id> are in use, including old IDs such as D17-1259.
            require(row["doi"].rsplit("/", 1)[-1].casefold() == paper.path.strip("/").casefold(),
                    "DOI and ACL Anthology ID differ")
        elif paper.hostname == "proceedings.mlr.press" and row["volume"]:
            require(paper.path.startswith(f"/v{row['volume']}/"), "PMLR volume and publication URL differ")
        elif paper.hostname in {"proceedings.iclr.cc", "proceedings.colm.cc", "proceedings.neurips.cc"}:
            require(f"/{row['year']}/" in paper.path, "conference year and publication URL differ")
            if paper.hostname == "proceedings.neurips.cc":
                require(("Datasets_and_Benchmarks" in paper.path) ==
                        (row["venue"] == "NeurIPS Datasets and Benchmarks"),
                        "NeurIPS track and publication URL differ")
        for field in ("key", "title", "paper", "doi"):
            value = row[field]
            if not value:
                continue
            if field == "paper":
                value = paper._replace(netloc=paper.netloc.lower(), path=paper.path.rstrip("/"),
                                       fragment="").geturl()
            elif field == "title":
                value = re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", value).casefold())
            elif field == "doi":
                value = value.casefold()
            require(value not in seen[field], f"duplicate {field}")
            seen[field].add(value)


def short_authors(names):
    family = [n.split(",")[0] if "," in n else n.split()[-1] for n in names.split(" and ")]
    return " and ".join(family) if len(family) <= 2 else family[0] + " et al."


def cell(text):
    return re.sub(r"([\[\]|])", r"\\\1", text).replace("<", "&lt;").replace(">", "&gt;")


def table(section, rows):
    heading = "What the survey covers" if survey(rows[0]) else "Contribution"
    lines = [f"<!-- papers: {section} -->", "", f"| Paper | Venue | {heading} | Resources |",
             "| --- | --- | --- | --- |"]
    for row in rows:
        paper = f"[{cell(row['title'])}]({row['paper']})<br>{cell(short_authors(row['authors']))}"
        venue = venue_label(row)
        links = []
        if row["alternate"]:
            if urlsplit(row["alternate"]).hostname == "iclr.cc":
                venue = f"[{venue}]({row['alternate']})"
            else:
                links.append(f"[Author version]({row['alternate']})")
        if row["resource"]:
            links.append(f"[{cell(row['resource'])}]({row['resource_url']})")
        lines.append(f"| {paper} | {venue} | {cell(row['note'])} | {' · '.join(links)} |")
    return "\n".join(lines + ["", "<!-- /papers -->"])


def anchor(heading):
    """GitHub fragment for the plain-text headings used in the catalogue."""
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


def check_links(markdown, sections=()):
    ids = [anchor(h) for h in re.findall(r"^#{1,6} (.+)$", markdown, re.MULTILINE)]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate Markdown heading or anchor")
    broken = set(re.findall(r"\]\(#([^)]+)\)", markdown)) - set(ids)
    if broken:
        raise ValueError("Broken section links: " + ", ".join(sorted(broken)))
    if sections:
        topics = markdown.partition("## Browse by topic\n")[2].partition("\n## ")[0]
        missing = [s for s in sections if f"](#{anchor(s)})" not in topics]
        if missing:
            raise ValueError("Missing from Browse by topic: " + ", ".join(missing))


def readme(source, rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["section"]].append(row)
    if (list(groups) != TABLE.findall(source) or len(COUNT.findall(source)) != 1
            or source.count("<!-- /papers -->") != len(groups)):
        raise ValueError("Check the README count marker and section markers against the CSV in reading order")
    for section in groups:
        if f"### {section}\n\n<!-- papers: {section} -->" not in source:
            raise ValueError(f"Missing or mismatched README heading for {section}")
    surveys = sum(map(survey, rows))
    summary = f"**{len(rows) - surveys} conference papers · {surveys} published surveys**"
    source = COUNT.sub(f"<!-- count -->{summary}<!-- /count -->", source)
    rendered = TABLE.sub(lambda m: table(m[1], groups[m[1]]), source)
    check_links(rendered, groups)
    return rendered


def bibtex(row):
    # AAAI registers its proceedings with Crossref as articles with a volume and issue.
    article = row["venue"] in JOURNALS or row["venue"] == "AAAI"
    kind = "article" if article else "inproceedings"
    fields = {"title": "{" + row["title"] + "}", "author": row["authors"],
              "journal" if article else "booktitle": row["publication"], "year": row["year"],
              "volume": row["volume"], "number": row["number"],
              "pages": re.sub(r"[-–]+", "--", row["pages"]), "doi": row["doi"], "url": row["paper"]}
    if row["pages"].startswith("Article "):
        fields["note"] = fields.pop("pages")
    if row["venue"] in {"ICML", "AISTATS"}:
        fields["series"] = "Proceedings of Machine Learning Research"
    lines = []
    for name, value in fields.items():
        if value:
            if name not in {"url", "doi"}:
                value = re.sub(r"([&%#_$])", r"\\\1", value)
            lines.append(f"  {name} = {{{value}}}")
    return f"@{kind}{{{row['key']},\n" + ",\n".join(lines) + "\n}\n"


def bibliography(rows):
    entries, links = [], {}
    start = 1
    for row in rows:
        entry = bibtex(row)
        entries.append(entry)
        end = start + entry.count("\n") - 1
        links[row["key"]] = f"papers.bib#L{start}-L{end}"
        start = end + 2  # One blank line separates entries.
    return "\n".join(entries), links


def venue_index(rows, citations):
    groups = defaultdict(lambda: defaultdict(list))
    surveys = []
    for row in rows:
        if survey(row):
            surveys.append(row)
        else:
            venue, _ = venue_track(row)
            groups[venue][row["year"]].append(row)
    lines = [
        "# Papers by venue and year", "",
        "[Browse by topic](README.md#browse-by-topic) · [Surveys](#surveys) · [CSV](papers.csv) · [BibTeX](papers.bib)", "",
        "## Conference papers", "",
        "Select a year to jump to that edition. Each citation key links to the full BibTeX entry. "
        "Counts cover this reading list and exclude the surveys listed separately below.", "",
        "| Conference | Total | Year (papers) |",
        "| --- | ---: | --- |",
    ]
    for venue, editions in sorted(groups.items()):
        counts = [f"[{y} ({len(editions[y])})](#{anchor(venue)}-{y})" for y in sorted(editions, reverse=True)]
        total = sum(map(len, editions.values()))
        lines.append(f"| {venue} | {total} | " + " · ".join(counts) + " |")

    def add_table(heading, papers):
        lines.extend(["", f"## {heading}", "", "| Paper | Topic | BibTeX |", "| --- | --- | --- |"])
        for row in papers:
            key = row["key"]
            paper = f"[{cell(row['title'])}]({row['paper']})"
            label = venue_label(row) if survey(row) else venue_track(row)[1]
            if label:
                paper += f" · {label}"
            section = row["section"]
            topic = f"[{section}](README.md#{anchor(section)})"
            lines.append(f"| {paper} | {topic} | [`{key}`]({citations[key]}) |")
        lines.extend(["", "[Back to conference index](#conference-papers)"])

    add_table("Surveys", sorted(surveys, key=lambda r: (-int(r["year"]), r["venue"], r["title"])))
    for venue, editions in sorted(groups.items()):
        for year in sorted(editions, reverse=True):
            add_table(f"{venue} {year}", sorted(editions[year], key=lambda r: r["title"].casefold()))
    rendered = "\n".join(lines) + "\n"
    check_links(rendered)
    return rendered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report outdated files without rewriting them")
    args = parser.parse_args()
    with (ROOT / "papers.csv").open(encoding="utf-8", newline="") as source:
        rows = read_catalogue(source)
    md = ROOT / "README.md"
    bib, citations = bibliography(rows)
    outputs = {md: readme(md.read_text(encoding="utf-8"), rows),
               ROOT / "papers.bib": bib,
               ROOT / "marl.bib": bibliography(multi_agent_papers(rows))[0],
               ROOT / "VENUES.md": venue_index(rows, citations)}
    for path, expected in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"{path.name} is out of date. Run python3 scripts/build.py")
        else:
            path.write_text(expected, encoding="utf-8")
    print(f"Checked {len(rows)} entries in {len(set(r['section'] for r in rows))} sections.")


if __name__ == "__main__":
    main()
