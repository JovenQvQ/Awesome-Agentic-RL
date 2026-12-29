# Contributing

[Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or [report a correction](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new). For a correction, please include the paper title and a source for the change.

## Selection

A research paper should let a reader answer three questions.

1. **What can the agent do?** Identify a decision such as issuing a query, editing a file, requesting a hint, choosing a tool, or updating memory.
2. **What happens next?** Identify the observation or state change that can influence a later decision. Logged interactions count for offline RL.
3. **What does reinforcement learning change?** Identify the policy, value estimate, or learned decision rule, and explain the reward or preference signal. A training environment or empirical study also qualifies when it directly evaluates agentic RL.

Use the archival record of a leading conference. Look in the [ACL Anthology](https://aclanthology.org/), [PMLR](https://proceedings.mlr.press/), [ICLR](https://proceedings.iclr.cc/), [NeurIPS](https://proceedings.neurips.cc/), or [COLM](https://proceedings.colm.cc/) proceedings, or use the publisher's DOI. For ICLR years before the proceedings archive, link the published OpenReview record and include the conference page.

Exclude workshops, preprint-only papers, submissions, and acceptance announcements. Check for earlier entries under a different title. Use the conference year and the published paper’s author order. When an index disagrees with the proceedings, check the PDF byline and any official corrections. Use the journal issue year for surveys, or the online publication year if there is no issue yet.

Surveys have their own section. They may appear in a journal, a conference survey track, or another peer-reviewed proceedings volume. A survey should explain the learning problem or a specific part of the agent's interaction loop.

## Making a pull request

1. Add one row to [papers.csv](papers.csv) in the most specific section. Reuse the section name of a nearby entry. Place each paper once, in reading order.
2. Copy the full author list in publication order, separating names with ` and `. For a multiword family name, use BibTeX’s `Family Name, Given Name` form and quote the whole CSV field. Use a unique citation key such as `zhou2024archer`. Keep existing keys stable.
3. Link the official record. Include a DOI when available. An optional second link can point to an open copy or the official conference page. Only link resources released by the authors. Leave unverified fields empty.
4. Write one original sentence about what the agent learns or what the study tests. Name a task, signal, or comparison that distinguishes it from nearby work.
5. Run `python3 scripts/build.py` and then `python3 scripts/build.py --check`. Both use the Python standard library. Check the external links and include the updated catalogue, README, and BibTeX file in the pull request. Edits made directly inside generated tables will be overwritten.

The build checks the catalogue structure and regenerates the tables and citations. Publication status, relevance, and resource ownership need human review.
