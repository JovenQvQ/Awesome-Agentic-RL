# Contributing

[Suggest a paper](https://github.com/JovenQvQ/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or [report a correction](https://github.com/JovenQvQ/Awesome-Agentic-RL/issues/new). For a correction, please include the paper title and a source for the change.

## Selection

A research paper should let a reader answer three questions.

1. **What can the agent do?** Identify a decision such as issuing a query, editing a file, requesting a hint, choosing a tool, or updating memory.
2. **What happens next?** Identify the observation or state change that can influence a later decision. Logged interactions count for offline RL.
3. **What does reinforcement learning change?** Identify the policy, value estimate, or learned decision rule, and explain the reward or preference signal. A training environment or empirical study also qualifies when it directly evaluates agentic RL.

Distinguish training from evaluation. A policy trained on single decisions can qualify when the paper tests it in a feedback loop. In that case, say where the loop occurs. A model that only predicts a plan or scores a static tool call needs evidence of interactive use to qualify.

For multi-agent papers, specify who learns and who stays fixed. A trained router, a team sharing one model, and a group of independently updated agents involve different learning problems. Identify who sees each observation and how a team outcome reaches individual decisions. The [MARL foundations](README.md#6-multi-agent-rl-foundations) section also covers selected non-language studies that isolate a coordination problem relevant to agent teams.

Use the archival record of a leading conference. Look in the [ACL Anthology](https://aclanthology.org/), [PMLR](https://proceedings.mlr.press/), [ICLR](https://proceedings.iclr.cc/), [NeurIPS](https://proceedings.neurips.cc/), or [COLM](https://proceedings.colm.cc/) proceedings, or use the publisher's DOI. For ICLR years before the proceedings archive, link the published OpenReview record and include the conference page.

Exclude workshops, extended abstracts, preprint-only papers, submissions, and acceptance announcements. Check for earlier entries under a different title. Use the conference year and the published paper’s author order. When an index disagrees with the proceedings, check the PDF byline and any official corrections. Use the journal issue year for surveys, or the online publication year if there is no issue yet.

Surveys have their own section. They may appear in a journal, a conference survey track, or another peer-reviewed proceedings volume. A survey should explain the learning problem or a specific part of the agent's interaction loop.

### When records disagree

Check the first page before replacing a byline with an automatic export. The catalogue follows the printed bylines for [MobileRL](https://proceedings.iclr.cc/paper_files/paper/2026/file/3b6aaffec941f98930753fa6d6de7263-Paper-Conference.pdf), [TRUST-SQL](https://aclanthology.org/2026.emnlp-main.2560.pdf), and [OmniReasoner](https://aclanthology.org/2026.emnlp-main.2157.pdf). Each online index lists one additional author. If a venue issues a correction, link it in your pull request.

Keep the publication title and the method name distinct. For example, the [ACL Anthology record](https://aclanthology.org/2025.acl-long.1459/) uses *MAPoRL2* in its citation, while the authors call their method *MAPoRL*.

Search for both the citation title and the PDF heading before adding a paper. For example, the [ICLR record for GEM](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b3956812189001f673d29c626bc897ae-Abstract-Conference.html) uses *Generalist LLMs*. The [published PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b3956812189001f673d29c626bc897ae-Paper-Conference.pdf) uses *Agentic LLMs* and includes Chuen Yang Beh in the byline. We use the record title and the printed author list. The [survey of process reward models](https://aclanthology.org/2026.acl-long.163/) also has a different [PDF title](https://aclanthology.org/2026.acl-long.163.pdf).

## Making a pull request

1. Add one row to [papers.csv](papers.csv) in the most specific section. Reuse the section name of a nearby entry. Place each paper once, in reading order.
2. Copy the full author list in publication order, separating names with ` and `. For a multiword family name, use BibTeX’s `Family Name, Given Name` form and quote the whole CSV field. Use a unique citation key such as `zhou2024archer`. Keep existing keys stable.
3. Link the official record and include a DOI when available. If a journal uses an article number in place of a page range, enter it as `Article 4` in `pages`. The build preserves it in the BibTeX note. An optional second link can point to an author version or the official conference page. Check for changes in title and byline. Only link resources released or endorsed by the authors. When a repository contains just a demo, inference scripts, or evaluation code, label it accordingly. Leave unverified fields empty.
4. Write a short original note about what the agent learns or what the study tests. Name a task, signal, or comparison that distinguishes it from nearby work. Include the method name when it differs from the paper title.
5. Regenerate the files, run the checks below, and verify the external links. Include [papers.csv](papers.csv), [README.md](README.md), [VENUES.md](VENUES.md), [papers.bib](papers.bib), and [marl.bib](marl.bib) in the pull request when they change.

## Building and checking the list

Run the following from the repository root using Python 3 and its standard library.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -B -m unittest discover -s tests
```

The build replaces the count and marked tables in the README and regenerates the venue index and both bibliographies. The `--check` command only reads files. It checks the CSV structure and compares identifiers, years, volumes, and tracks against supported publication URLs. The tests verify citation line ranges. Publication status, relevance, bylines, and release contents still need human review.

The multi-agent bibliography includes the multi-agent surveys, team and strategy sections, and MARL foundations. For a new multi-agent section, update `MARL_SECTIONS` in [scripts/build.py](scripts/build.py). For a paper filed elsewhere that also studies multi-agent learning, add its key to `MARL_CROSS_REFERENCES`. Keep one row per paper in the CSV.

- **New topics** need a link under *Browse by topic* and a matching third-level heading in the README. Copy a nearby pair of `<!-- papers: Topic name -->` and `<!-- /papers -->` markers. Keep headings and CSV sections in the same order. Survey sections start with `Surveys `.
- **New venues** need a check of the publisher’s citation format. Register the venue in the appropriate set near the top of [scripts/build.py](scripts/build.py). The conference and survey categories are independent of BibTeX entry type. For example, AAAI registers its conference papers as articles with both a volume and an issue.
