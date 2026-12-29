# Contributing

[Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or [report a correction](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new). For a correction, please include the paper title and a source for the change.

## Selection

A research paper should let a reader answer three questions.

1. **What can the agent do?** Identify a decision such as issuing a query, editing a file, requesting a hint, choosing a tool, or updating memory.
2. **What happens next?** Identify the observation or state change that can influence a later decision. Logged interactions count for offline RL.
3. **What does reinforcement learning change?** Identify the policy, value estimate, or learned decision rule, and explain the reward or preference signal. A training environment or empirical study also qualifies when it directly evaluates agentic RL.

Use the archival record of a leading conference, including the published OpenReview record for ICLR. Exclude workshop papers, preprints, submission pages, and acceptance announcements. For a paper with several versions, use the published title, author order, and conference year. Check for an earlier entry under a different name.

Surveys have their own section. They may appear in a journal, a conference survey track, or another peer-reviewed proceedings volume. A survey should explain the learning problem or a specific part of the agent's interaction loop.

## Making a pull request

1. Add one row to [papers.csv](papers.csv) in the most specific section. Reuse the section name of a nearby entry. Place each paper once, in reading order.
2. Copy the full author list in publication order, separating names with ` and `. Use a unique citation key such as `zhou2024archer`. Keep existing keys stable.
3. Link the official record. Include a DOI when available. An optional second link can point to an open copy or the official conference page. Only link resources released by the authors. Leave unverified fields empty.
4. Write one original sentence about what the agent learns or what the study tests. Name a task, signal, or comparison that distinguishes it from nearby work.
5. Run `python3 scripts/build.py` and then `python3 scripts/build.py --check`. Both use the Python standard library. Check the external links and include the updated catalogue, README, and BibTeX file in the pull request.

The build checks the catalogue structure and regenerates the tables and citations. Publication status, relevance, and resource ownership need human review.
