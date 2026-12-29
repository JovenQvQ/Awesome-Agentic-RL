# Awesome Agentic RL

A reading list on **reinforcement learning for language and multimodal agents**. How does an agent learn which action to take next when it can observe the consequences, but the reward may come much later?

Updated 29 December 2026 · <!-- count -->**0 conference papers · 16 surveys**<!-- /count --> · [CSV](papers.csv) · [BibTeX](papers.bib) · [Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml)

## Surveys

### Surveys on agent training

<!-- papers: Surveys on agent training -->

| Paper | Venue | What the survey covers | Resources |
| --- | --- | --- | --- |
| [The Landscape of Agentic Reinforcement Learning for LLMs: A Survey](https://openreview.net/forum?id=RY19y2RI1O)<br>Zhang et al. | TMLR 2026 | Explains why delayed rewards and partial observations matter, then maps capabilities such as planning and memory to the tasks that exercise them. | [Open copy](https://arxiv.org/abs/2509.02547) · [List](https://github.com/HHHHHejia/Awesome-AgenticLLM-RL-Papers) |
| [A Survey of the Training Process of LLM-Based Agents](https://aclanthology.org/2026.aacl-long.35/)<br>Zhang et al. | AACL-IJCNLP 2026 | Follows a training run from environment design and trajectory collection to the choice of learning signal and policy objective. |  |
| [A Survey on the Optimization of Large Language Model-based Agents](https://doi.org/10.1145/3789261)<br>Du et al. | ACM Computing Surveys 2026 | Compares updates to model weights with changes to prompts and retrieved knowledge, and traces how each approach uses experience. | [Open copy](https://arxiv.org/abs/2503.12434) · [List](https://github.com/YoungDubbyDu/Awesome-LLM-Agent-Optimization-Papers) |
| [The Evolving Landscape of LLM- and VLM-Integrated Reinforcement Learning](https://ijcai.org/proceedings/2025/1181)<br>Schoepp et al. | IJCAI 2025 (Survey Track) | Distinguishes three roles a language or vision-language model can play in an RL system by asking whether it acts, plans, or scores behavior. |  |
| [A Survey on the Feedback Mechanism of LLM-based AI Agents](https://ijcai.org/proceedings/2025/1175)<br>Liu et al. | IJCAI 2025 (Survey Track) | Compares feedback an agent generates itself with signals from its environment, other agents, and people. | [List](https://github.com/kevinson7515/Agents-Feedback-Mechanisms) |
| [Beyond Scaling: A Survey of Data-Efficient Learning for LLM Agents](https://ijcai.org/proceedings/2026/893)<br>Wang et al. | IJCAI 2026 (Survey Track) | Organizes ways to learn from fewer real interactions, including augmenting experience, changing the agent’s structure, and reusing prior knowledge. |  |
| [Toward evolutionary intelligence: A survey of LLM-based agentic systems with multi-agent reinforcement learning](https://doi.org/10.1016/j.aiopen.2026.09.001)<br>Yang et al. | AI Open 2026 | Traces how language models and RL work together in teams, from specifying rewards to jointly adapting the policies of multiple agents. | [List](https://github.com/USC-Melady/LLM-based-Multi-agent-Systems-Learning-Paradigms-Review) |

<!-- /papers -->

### Surveys by component and task

<!-- papers: Surveys by component and task -->

| Paper | Venue | What the survey covers | Resources |
| --- | --- | --- | --- |
| [A Comprehensive Survey of Process Reward Models: Data Generation, Model Construction, and Usage](https://aclanthology.org/2026.acl-long.163/)<br>Zheng et al. | ACL 2026 | Connects the labels used to train step evaluators with two uses of their scores, guiding search at inference time and supplying rewards during training. | [List](https://github.com/despzcm/Survey-of-Process-Reward-Model) |
| [Tool Learning with Foundation Models](https://doi.org/10.1145/3704435)<br>Qin et al. | ACM Computing Surveys 2025 | Breaks tool use into understanding a request, decomposing it, and selecting tools, then examines how training transfers to unfamiliar tools. | [Open copy](https://arxiv.org/abs/2304.08354) |
| [A Survey of Large Language Model-Based Search Agents](https://aclanthology.org/2026.acl-long.374/)<br>Xi et al. | ACL 2026 | Compares how search agents interpret a request, plan repeated retrieval, and evaluate the evidence they collect. | [List](https://github.com/YunjiaXi/Awesome-Search-Agent-Papers) |
| [OS Agents: A Survey on MLLM-based Agents for Computer, Phone and Browser Use](https://aclanthology.org/2025.acl-long.369/)<br>Hu et al. | ACL 2025 | Maps the models and interfaces used to observe screens and take actions across computers, phones, and browsers. | [Project](https://os-agent-survey.github.io/) |
| [Reward Engineering for Software Tasks: A Survey of Reinforcement Learning Approaches](https://aclanthology.org/2026.findings-emnlp.1446/)<br>Masud et al. | EMNLP 2026 (Findings) | Compares compiler output, tests, coverage, and learned preferences as rewards for code generation and repair. |  |
| [Reinforcement Learning for Multimodal Foundation Models: A Survey](https://doi.org/10.1145/3837760)<br>Wu et al. | ACM Computing Surveys 2026 | Relates the choice of reward and policy optimizer to evaluation in multimodal models, including vision-language-action policies. | [List](https://github.com/weijiawu/Awesome-RL-for-Multimodal-Foundation-Models) |
| [From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms](https://aclanthology.org/2026.findings-acl.2069/)<br>Luo et al. | ACL 2026 (Findings) | Distinguishes saving raw trajectories, reflecting on them, and extracting reusable experience for later tasks. | [List](https://github.com/FeishuLuo/Evolving-LLM-Agent-Memory-Survey) |
| [Context Compression for LLM Agents: A Survey of Methods, Failure Modes, and Evaluation](https://aclanthology.org/2026.emnlp-main.2396/)<br>Wang et al. | EMNLP 2026 | Separates poor timing of a compression decision from information lost during compression and failures to recover retained evidence. | [List](https://github.com/YerbaPage/Awesome-Agent-Context-Compression) |
| [A Survey on Evaluation of LLM-based Agents](https://aclanthology.org/2026.findings-acl.1330/)<br>Yehudai et al. | ACL 2026 (Findings) | Compares domain-specific and general agent evaluations, highlighting what task success alone misses about cost, safety, and robustness. | [List](https://github.com/Asaf-Yehudai/LLM-Agent-Evaluation-Survey) |

<!-- /papers -->

## Contributing

[Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or read the [selection and contribution guide](CONTRIBUTING.md).

## License

The original notes and organization are licensed under [CC BY 4.0](LICENSE). The linked papers, code, models, and datasets retain their own licenses.
