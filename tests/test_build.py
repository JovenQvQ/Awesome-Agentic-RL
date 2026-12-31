"""Offline regression tests for catalogue edits and cross-file links."""
import io
import re
import unittest

from scripts import build


def paper(**changes):
    row = dict.fromkeys(build.FIELDS, "")
    row.update(key="lee2025search", section="Search and retrieval", title="Search-RL",
               authors="J. Lee and A. Chen", venue="ICML", year="2025",
               paper="https://proceedings.mlr.press/v267/lee25a.html",
               note="Tests search.", publication="Proceedings of ICML", pages="11-23")
    row.update(changes)
    return row


class ValidationTests(unittest.TestCase):
    def test_repeated_column_cannot_overwrite_a_field(self):
        header = ",".join(build.FIELDS) + ",pages"
        values = ",".join(paper().values()) + ",99-101"
        with self.assertRaisesRegex(ValueError, "line 1"):
            build.read_catalogue(io.StringIO(header + "\n" + values))

    def test_publication_identifiers(self):
        for record, prefix in [("D17-1259", "10.18653/v1/"), ("2026.emnlp-main.1", "10.18653/")]:
            row = paper(venue="EMNLP", doi=prefix + record, paper=f"https://aclanthology.org/{record}/")
            build.validate([row])
            with self.assertRaisesRegex(ValueError, "Anthology ID"):
                build.validate([dict(row, doi=prefix + "wrong")])
        with self.assertRaisesRegex(ValueError, "PMLR volume"):
            build.validate([paper(volume="306")])
        build.validate([paper(volume="267")])

    def test_proceedings_edition_and_track(self):
        link = "https://proceedings.neurips.cc/paper_files/paper/2022/hash/a-Abstract-Datasets_and_Benchmarks.html"
        row = paper(venue="NeurIPS Datasets and Benchmarks", year="2022", paper=link)
        build.validate([row])
        with self.assertRaisesRegex(ValueError, "NeurIPS track"):
            build.validate([dict(row, venue="NeurIPS")])
        with self.assertRaisesRegex(ValueError, "conference year"):
            build.validate([dict(row, year="2023")])

    def test_rejects_invalid_rows_before_rendering(self):
        for changes in [{"authors": "A and  and B"}, {"authors": "A and "},
                        {"authors": "A and , Smith"}, {"authors": "A; B"},
                        {"title": "Unclosed {"}, {"publication": "Bad }"},
                        {"note": "Two\nlines"}, {"year": "202x"}, {"pages": "98-19"},
                        {"resource": "Code"}, {"resource_url": "https://example.org"},
                        {"paper": "https://arxiv.org/abs/2501.00001"},
                        {"paper": "https://export.arxiv.org/abs/2501.00001"},
                        {"paper": "https://doi.org/10.1234/a", "doi": "10.1234/b"},
                        {"extra": "unexpected column"}, {"pages": None}]:
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "line 2"):
                build.validate([paper(**changes)])

    def test_rejects_normalized_duplicates(self):
        other = paper(key="lee2025next", title="Other", paper="https://example.org/b")
        for changes, field in [({"key": "lee2025search"}, "key"),
                               ({"title": "SEARCH RL!"}, "title"),
                               ({"paper": paper()["paper"] + "/#abstract"}, "paper"),
                               ({"doi": "10.1234/abc"}, "doi")]:
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, f"duplicate {field}"):
                build.validate([paper(doi="10.1234/ABC"), dict(other, **changes)])

    def test_journals_and_findings_require_survey_section(self):
        for venue in (*build.JOURNALS, "ACL Findings", "IJCAI Survey Track"):
            with self.subTest(venue=venue):
                build.validate([paper(section="Surveys on agent training", venue=venue)])
                with self.assertRaisesRegex(ValueError, "conference venue"):
                    build.validate([paper(venue=venue)])

    def test_unregistered_venue_needs_a_bibliography_decision(self):
        with self.assertRaisesRegex(ValueError, "unknown venue"):
            build.validate([paper(section="Surveys on agent training", venue="New Journal")])

    def test_sections_stay_together(self):
        second = paper(key="other", title="Other", paper="https://example.org/b", section="Reward design")
        with self.assertRaisesRegex(ValueError, "together"):
            build.validate([paper(), second, paper()])


class RenderingTests(unittest.TestCase):
    def test_surnames_and_escaped_cells(self):
        self.assertEqual(build.short_authors("De Luca, Ana and J. Lee"), "De Luca and Lee")
        self.assertEqual(build.short_authors("A Li and B Yu and C Wu"), "Li et al.")
        self.assertEqual(build.cell("x|y [2] < 4"), r"x\|y \[2\] &lt; 4")
        row = paper(resource="Code | Data", resource_url="https://example.org/repo")
        self.assertIn(r"[Code \| Data]", build.table(row["section"], [row]))

    def test_bibtex_types_and_case_protection(self):
        conference = build.bibtex(paper(title="RL & LLMs"))
        self.assertIn("@inproceedings{", conference)
        self.assertIn(r"title = {{RL \& LLMs}}", conference)
        self.assertIn("pages = {11--23}", conference)
        self.assertIn("series = {Proceedings of Machine Learning Research}", conference)
        for venue in ("AAAI", "IEEE TNNLS", "TMLR"):
            article = build.bibtex(paper(venue=venue))
            self.assertTrue(article.startswith("@article{"))
            self.assertIn("journal = ", article)
            self.assertNotIn("booktitle", article)

    def test_tracks_and_alternate_versions(self):
        self.assertEqual(build.venue_label(paper(venue="KDD Applied Data Science")),
                         "KDD 2025 (Applied Data Science)")
        self.assertEqual(build.venue_label(paper(venue="ACL Findings")), "ACL 2025 (Findings)")
        row = paper(alternate="https://arxiv.org/abs/2501.00001")
        self.assertIn("[Author version]", build.table(row["section"], [row]))

    def test_journal_article_numbers_are_not_pages(self):
        row = paper(section="Surveys on multi-agent learning", venue="JAAMAS", pages="Article 4")
        build.validate([row])
        entry = build.bibtex(row)
        self.assertIn("note = {Article 4}", entry)
        self.assertNotIn("pages =", entry)
        for changes in ({"pages": "Article x"}, {"venue": "ICML"}):
            with self.assertRaisesRegex(ValueError, "article number"):
                build.validate([dict(row, **changes)])

    def test_year_links_and_conference_series(self):
        rows = [paper(venue="AISTATS"), paper(venue="IJCAI", key="lee2019search", year="2019"),
                paper(venue="IJCAI", key="lee2026search", year="2026")]
        bib, citations = build.bibliography(rows)
        self.assertEqual(bib.count("series = {Proceedings of Machine Learning Research}"), 1)
        index = build.venue_index(rows, citations)
        self.assertIn("| IJCAI | 2 | [2026 (1)](#ijcai-2026) · [2019 (1)](#ijcai-2019) |", index)
        self.assertIn("[2025 (1)](#aistats-2025)", index)

    def test_navigation(self):
        content = "## Browse by topic\n\n[Help](#tools-and-help)\n\n### Tools, and help\n"
        build.check_links(content, ["Tools, and help"])
        with self.assertRaisesRegex(ValueError, "Broken section"):
            build.check_links(content.replace("#tools-and-help", "#missing"))
        with self.assertRaisesRegex(ValueError, "Missing from Browse"):
            build.check_links(content, ["Other topic"])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            build.check_links(content + "### Tools and help\n")

    def test_readme_requires_matching_markers(self):
        with self.assertRaisesRegex(ValueError, "markers"):
            build.readme("<!-- count --><!-- /count -->", [paper()])

    def test_multi_agent_export_uses_full_catalogue_entries(self):
        with (build.ROOT / "papers.csv").open(encoding="utf-8", newline="") as source:
            rows = build.read_catalogue(source)
        self.assertLessEqual(build.MARL_SECTIONS, {row["section"] for row in rows})
        self.assertLessEqual(build.MARL_CROSS_REFERENCES, {row["key"] for row in rows})
        selected = build.multi_agent_papers(rows)
        keys = {row["key"] for row in selected}
        self.assertIn("foerster2018coma", keys)
        self.assertIn("jaques2019influence", keys)
        self.assertIn("wei2026communication", keys)
        self.assertIn("yu2026simulator", keys)
        self.assertNotIn("yao2022webshop", keys)
        entries = (build.ROOT / "papers.bib").read_text(encoding="utf-8").strip().split("\n\n")
        expected = [entry for entry in entries if entry.split("{", 1)[1].split(",", 1)[0] in keys]
        self.assertEqual(len(expected), len(selected))
        self.assertEqual((build.ROOT / "marl.bib").read_text(encoding="utf-8"), "\n\n".join(expected) + "\n")

    def test_complete_catalogue_and_citation_ranges(self):
        with (build.ROOT / "papers.csv").open(encoding="utf-8", newline="") as source:
            rows = build.read_catalogue(source)
        source = (build.ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(build.readme(source, rows), source)
        bib, citations = build.bibliography(rows)
        lines = bib.splitlines()
        index = build.venue_index(rows, citations)
        self.assertEqual(index.count("](papers.bib#L"), len(rows))
        for row in rows:
            key = row["key"]
            with self.subTest(key=key):
                self.assertIn(f"[`{key}`]({citations[key]})", index)
                first, last = map(int, re.findall(r"L(\d+)", citations[key]))
                self.assertEqual(lines[first - 1:last], build.bibtex(row).splitlines())
