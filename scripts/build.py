"""Render the reading list and bibliography from papers.csv. No network access."""
import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TABLE = re.compile(r"<!-- papers: (.+?) -->\n.*?<!-- /papers -->", re.DOTALL)
COUNT = re.compile(r"<!-- count -->.*?<!-- /count -->")
JOURNALS = {"ACM Computing Surveys", "AI Open", "TMLR"}


def survey(row):
    return row["section"].startswith("Surveys ")


def validate(rows):
    seen = defaultdict(set)
    for i, row in enumerate(rows, start=2):
        def require(condition, message):
            if not condition:
                raise ValueError(f"papers.csv line {i} — {message}")

        require(None not in row and None not in row.values(), "wrong column count")
        for field in ("key", "title", "section", "authors", "year", "venue", "paper", "note", "publication"):
            require(row[field].strip(), f"missing {field}")
        require(re.fullmatch(r"[a-z0-9]+", row["key"]), "use a lowercase alphanumeric key")
        require(re.fullmatch(r"20\d\d", row["year"]), "expected a four-digit year")
        require(bool(row["resource"]) == bool(row["resource_url"]), "incomplete resource link")
        for field in ("paper", "alternate", "resource_url"):
            url = row[field]
            if url:
                parts = urlsplit(url)
                require(parts.scheme == "https" and parts.hostname and not re.search(r"[\s()|]", url),
                        f"invalid {field} URL")
        require("arxiv.org" not in urlsplit(row["paper"]).netloc, "use the publication as the primary link")
        require(survey(row) or row["venue"] not in JOURNALS, "research entries need a conference venue")
        for field in ("key", "title", "paper", "doi"):
            value = row[field].strip().rstrip("/")
            if not value:
                continue
            if field == "title":
                value = re.sub(r"[\W_]", "", value.casefold())
            require(value not in seen[field], f"duplicate {field}")
            seen[field].add(value)


def short_authors(names):
    family = [n.split()[-1] for n in names.split(" and ")]
    return " and ".join(family) if len(family) <= 2 else family[0] + " et al."


def cell(text):
    return text.replace("|", r"\|").replace("\n", " ")


def table(section, rows):
    heading = "What the survey covers" if survey(rows[0]) else "Contribution"
    lines = [f"<!-- papers: {section} -->", "", f"| Paper | Venue | {heading} | Resources |",
             "| --- | --- | --- | --- |"]
    for row in rows:
        paper = f"[{cell(row['title'])}]({row['paper']})<br>{cell(short_authors(row['authors']))}"
        venue = f"{row['venue']} {row['year']}"
        if " Findings " in venue:
            venue = venue.replace(" Findings ", " ") + " (Findings)"
        if " Survey Track " in venue:
            venue = venue.replace(" Survey Track ", " ") + " (Survey Track)"
        links = []
        if row["alternate"]:
            if row["venue"] == "ICLR":
                venue = f"[{venue}]({row['alternate']})"
            else:
                links.append(f"[Open copy]({row['alternate']})")
        if row["resource"]:
            links.append(f"[{row['resource']}]({row['resource_url']})")
        lines.append(f"| {paper} | {venue} | {cell(row['note'])} | {' · '.join(links)} |")
    return "\n".join(lines + ["", "<!-- /papers -->"])


def readme(source, rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["section"]].append(row)
    if list(groups) != TABLE.findall(source) or len(COUNT.findall(source)) != 1:
        raise ValueError("Check the README count marker and section markers against the CSV in reading order")
    surveys = sum(map(survey, rows))
    summary = f"**{len(rows) - surveys} conference papers · {surveys} surveys**"
    source = COUNT.sub(f"<!-- count -->{summary}<!-- /count -->", source)
    return TABLE.sub(lambda m: table(m[1], groups[m[1]]), source)


def bibtex(row):
    journal = row["venue"] in JOURNALS
    kind = "article" if journal else "inproceedings"
    fields = {"title": "{" + row["title"] + "}", "author": row["authors"],
              "journal" if journal else "booktitle": row["publication"], "year": row["year"],
              "volume": row["volume"], "number": row["number"],
              "pages": re.sub(r"[-–]+", "--", row["pages"]), "doi": row["doi"], "url": row["paper"]}
    if row["venue"] == "ICML":
        fields["series"] = "Proceedings of Machine Learning Research"
    lines = []
    for name, value in fields.items():
        if value:
            if name not in {"url", "doi"}:
                value = re.sub(r"([&%#_$])", r"\\\1", value)
            lines.append(f"  {name} = {{{value}}}")
    return f"@{kind}{{{row['key']},\n" + ",\n".join(lines) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report outdated files without rewriting them")
    args = parser.parse_args()
    with (ROOT / "papers.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    validate(rows)
    md = ROOT / "README.md"
    outputs = {md: readme(md.read_text(encoding="utf-8"), rows),
               ROOT / "papers.bib": "\n".join(map(bibtex, rows))}
    for path, expected in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"{path.name} is out of date. Run python3 scripts/build.py")
        else:
            path.write_text(expected, encoding="utf-8")
    print(f"Checked {len(rows)} entries in {len(set(r['section'] for r in rows))} sections.")


if __name__ == "__main__":
    main()
