# Awesome Agentic RL

A reading list on **reinforcement learning for language and multimodal agents**. How does an agent learn which action to take next when it can observe the consequences, but the reward may come much later?

Updated 30 December 2026 · <!-- count -->**36 conference papers · 16 surveys**<!-- /count --> · [CSV](papers.csv) · [BibTeX](papers.bib) · [Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml)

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

## 1. Learning from interaction

An action can span several tokens. A subgoal can span several actions. The methods below differ in which of those units they score, and how they use the score to update the policy.

### Policies and value functions

<!-- papers: Policies and value functions -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Grounding Large Language Models in Interactive Environments with Online Reinforcement Learning](https://proceedings.mlr.press/v202/carta23a.html)<br>Carta et al. | ICML 2023 | Updates a language model online as it follows navigation instructions in a text environment, testing which skills transfer to new goals. | [Code](https://github.com/flowersteam/Grounding_LLMs_with_online_RL) |
| [True Knowledge Comes from Practice: Aligning Large Language Models with Embodied Environments via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2024/hash/ee60f53717bd9c2abdcca66dfbec65da-Abstract-Conference.html)<br>Tan et al. | ICLR 2024 | Scores the valid actions in an embodied environment and trains small adapters shared by a language model’s actor and critic. | [Code](https://github.com/WeihaoTan/TWOSOME) |
| [Fine-Tuning Large Vision-Language Models as Decision-Making Agents via Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c848b7d3adc08fcd0bf1df3101ba6728-Abstract-Conference.html)<br>Zhai et al. | NeurIPS 2024 | Parses a vision-language model’s text into an executable action and uses the resulting task reward to train the model. | [Code](https://github.com/RL4VLM/RL4VLM) |
| [ArCHer: Training Language Model Agents via Hierarchical Multi-Turn RL](https://proceedings.mlr.press/v235/zhou24t.html)<br>Zhou et al. | ICML 2024 | Learns a value function over complete utterances from past interactions and uses it to update the policy that generates individual tokens. | [Code](https://github.com/YifeiZhou02/ArCHer) |
| [Reinforcing LLM Agents via Policy Optimization with Action Decomposition](https://proceedings.neurips.cc/paper_files/paper/2024/hash/bc09efb501c801ed92e181e26a885c2d-Abstract-Conference.html)<br>Wen et al. | NeurIPS 2024 | Decomposes each action into tokens and derives a Bellman update that propagates credit both within an action and across actions. | [Code](https://github.com/morning9393/ADRL) |
| [Retrospex: Language Agent Meets Offline Reinforcement Learning Critic](https://aclanthology.org/2024.emnlp-main.268/)<br>Xiang et al. | EMNLP 2024 | Trains a critic on past interactions and combines its action values with language model probabilities to choose the next move. | [Code](https://github.com/Yufei-Xiang/Retrospex) |
| [Divide and Conquer: Grounding LLMs as Efficient Decision-Making Agents via Offline Hierarchical Reinforcement Learning](https://proceedings.mlr.press/v267/hu25q.html)<br>Hu et al. | ICML 2025 | Learns a planner from logged trajectories and trains a controller to execute its instructions in ScienceWorld and ALFWorld. | [Code](https://github.com/NJU-RL/GLIDER) |
| [HiPER: Hierarchical Plan–Execute RL for Multi-Turn LLM Agents](https://proceedings.mlr.press/v306/peng26h.html)<br>Peng et al. | ICML 2026 | Trains an agent to keep or switch subgoals across turns and assigns separate credit to subgoal transitions and individual actions. | [Code](https://github.com/JonP07/HiPER-agent) |

<!-- /papers -->

### Credit across turns

<!-- papers: Credit across turns -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Group-in-Group Policy Optimization for LLM Agent Training](https://proceedings.neurips.cc/paper_files/paper/2025/hash/420c9f777c0b4f78d515e53cf74d58b2-Abstract-Conference.html)<br>Feng et al. | NeurIPS 2025 | Compares complete episodes, then groups actions taken from the same state across episodes to estimate which choices helped locally. | [Code](https://github.com/langfengQ/verl-agent) |
| [Hierarchy-of-Groups Policy Optimization for Long-Horizon Agentic Tasks](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2e7eb932f93d5db3b61c7a001e72fd0f-Abstract-Conference.html)<br>He et al. | ICLR 2026 | Groups steps by how much history they share and combines the resulting advantage estimates to distinguish similar observations reached by different routes. | [Code](https://github.com/langfengQ/verl-agent/tree/master/recipe/hgpo) |
| [Beyond Trajectory-Level Attribution: Graph-Based Credit Assignment for Agentic Reinforcement Learning](https://proceedings.mlr.press/v306/cheng26e.html)<br>Cheng et al. | ICML 2026 | Merges sampled trajectories into a graph and credits a transition when it shortens the estimated distance to the goal. | [Code](https://github.com/langfengQ/verl-agent/tree/master/recipe/GraphGPO) |
| [Tree Search for LLM Agent Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8c7304e77c832ddc70075dfee081ca6c-Abstract-Conference.html)<br>Ji et al. | ICLR 2026 | Shares prefixes in a search tree and compares the outcomes of different continuations to score individual interaction steps. | [Code](https://github.com/AMAP-ML/Tree-GRPO) |
| [Agentic Reinforcement Learning with Implicit Step Rewards](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d1e6739f319be4ba8e748cc05f23bba1-Abstract-Conference.html)<br>Liu et al. | ICLR 2026 | Alternates policy updates with training a preference model that supplies action rewards without explicit step labels or extra environment runs. | [Code](https://github.com/Tongyi-ConvAI/Qwen-Character/tree/main/CharacterRL-iStar) |
| [From Outcomes to Actions: Leveraging Hindsight for Long-Horizon Language Agent Training](https://proceedings.mlr.press/v306/jiang26y.html)<br>Jiang et al. | ICML 2026 | Compares the policy’s intended actions with those suggested by hindsight to estimate which earlier decisions shaped the outcome. | [Code](https://github.com/Jiangzs1028/hpo) |
| [When Denser Credit Is Not Enough: Evidence-Calibrated Policy Optimization for Long-Horizon LLM Agent Training](https://aclanthology.org/2026.emnlp-main.172/)<br>Li et al. | EMNLP 2026 | Reduces the weight of local credit estimates when few samples support an action or repeated trials of it produce inconsistent outcomes. | [Code](https://github.com/AgentQ0/ECPO) |
| [TRACE-GRPO: Teacher-Refined Advantage Credit Estimation for Long-Horizon Agentic RL](https://aclanthology.org/2026.emnlp-main.1522/)<br>Liu et al. | EMNLP 2026 | Uses a teacher’s critique to redistribute credit across turns and tokens, including when all sampled episodes receive the same reward. | [Code](https://github.com/Lau-Jonathan/TRACE-GRPO) |

<!-- /papers -->

**Compare the grouping rule.** GiGPO asks which action worked best from a repeated state. HGPO also considers the history that led there. GraphGPO connects runs in a graph and estimates progress toward the goal. These choices matter when the agent sees the same screen after taking different actions.

### Reward design

<!-- papers: Reward design -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ARIA: Training Language Agents with Intention-driven Reward Aggregation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9e13188461115e17a4e719d5c00cb35d-Abstract-Conference.html)<br>Yang et al. | NeurIPS 2025 | Clusters utterances by intent so that different phrasings of a negotiation move or question can share reward information. | [Code](https://github.com/rhyang2021/ARIA) |
| [ResT: Reshaping Token-Level Policy Gradients for Tool-Use Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8730837e119f6b5d1b25f6da1dc2c28a-Abstract-Conference.html)<br>Lin et al. | ICLR 2026 | Reweights token gradients by entropy as the agent learns tool syntax, gradually shifting more weight to the reasoning behind a call. | [Code](https://github.com/1229095296/ResT_Tool_use_LLM) |
| [SOAR: Supervision from Observation for Agentic Reinforcement Learning](https://aclanthology.org/2026.acl-long.1624/)<br>Li et al. | ACL 2026 | Trains on the observations that follow an action, giving greater weight to tool responses when the agent was confident in its choice. | [Code](https://github.com/Mimasss2/SOAR) |
| [GLARE: Scalable Neuro-Symbolic Reward Shaping for LLM Agents via Group-Level Automata](https://proceedings.mlr.press/v306/yan26k.html)<br>Yan et al. | ICML 2026 | Converts events in ALFWorld into logical conditions and rewards progress as the agent satisfies them in sequence. | [Code](https://github.com/USTC-AIR-Lab/GLARE) |
| [Towards Pareto-Optimal Tool-Integrated Agents with Pareto Ranking Policy Optimization](https://proceedings.mlr.press/v306/li26es.html)<br>Li et al. | ICML 2026 | Adjusts reward weights as training progresses to explore different trade-offs between answer accuracy and the cost of using tools. | [Code](https://github.com/Applied-Machine-Learning-Lab/ICML2026_ParetoPO) |
| [ArenaRL: Scaling RL for Open-Ended Agents via Tournament-based Relative Ranking](https://proceedings.mlr.press/v306/zhang26r.html)<br>Zhang et al. | ICML 2026 | Runs pairwise tournaments among candidate trajectories to turn rubric judgments into relative rewards for open-ended tasks. | [Code](https://github.com/Alibaba-NLP/qqr) |

<!-- /papers -->

### Exploration and skill reuse

<!-- papers: Exploration and skill reuse -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Towards Efficient Online Tuning of VLM Agents via Counterfactual Soft Reinforcement Learning](https://proceedings.mlr.press/v267/feng25n.html)<br>Feng et al. | ICML 2025 | Tests which tokens change an executable action when replaced, then focuses exploration on those tokens in device control and games. | [Code](https://github.com/langfengQ/CoSo) |
| [Agentic Reinforced Policy Optimization](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1c58e53bdf1fb045440256fd567531ae-Abstract-Conference.html)<br>Dong et al. | ICLR 2026 | Branches a trajectory when uncertainty rises after a tool response, then compares how the alternative continuations turn out. | [Code](https://github.com/RUC-NLPIR/ARPO) |
| [SPARK: Strategic Policy-Aware Exploration via Dynamic Branching for Long-Horizon Agentic Learning](https://aclanthology.org/2026.acl-long.1100/)<br>Wu et al. | ACL 2026 | Uses the policy’s own signals to spend a limited sampling budget on alternative actions at critical decisions. | [Code](https://github.com/jinyangwu/SPARK) |
| [T²PO: Uncertainty-Guided Exploration Control for Stable Multi-Turn Agentic Reinforcement Learning](https://proceedings.mlr.press/v306/wang26ah.html)<br>Wang et al. | ICML 2026 | Monitors changes in uncertainty to intervene during reasoning and resample turns that yield little new information. | [Code](https://github.com/WillDreamer/T2PO) |
| [Meta-RL Induces Exploration in Language Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/06c6b876c4890d4d57442365d7e6d864-Abstract-Conference.html)<br>Jiang et al. | ICLR 2026 | Optimizes reward across episodes so an agent can explore on early attempts and use feedback from them on later attempts. |  |
| [Learn the Ropes, Then Trust the Wins: Self-imitation with Progressive Exploration for Agentic Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html)<br>Qin et al. | ICLR 2026 | Encourages frequent tool interaction early in training and gradually shifts toward replaying successful behavior from the agent’s own experience. | [Code](https://github.com/TencentYoutuResearch/SPEAR) |
| [Reinforcement Learning for Self-Improving Agent with Skill Library](https://aclanthology.org/2026.acl-long.69/)<br>Wang et al. | ACL 2026 | Trains on chains of related tasks so that a skill written during one episode can earn credit through its use in later ones. | [Code](https://github.com/amazon-science/SAGE) |
| [Dynamic Dual-Granularity Skill Bank for Agentic RL](https://aclanthology.org/2026.emnlp-main.491/)<br>Tu et al. | EMNLP 2026 | Compares runs with and without retrieved skills to learn which task plans and step-level corrections are useful. | [Code](https://github.com/TU2021/D2Skill-AgenticRL) |
| [Skill Reuse as Compression in Agentic RL](https://aclanthology.org/2026.emnlp-main.821/)<br>Xu et al. | EMNLP 2026 | Builds a dictionary from successful trajectories and rewards agents for solving new tasks with short sequences of reusable skills. | [Code](https://github.com/ARC-ASU/ReuseRL) |

<!-- /papers -->

### Training cost and stability

<!-- papers: Training cost and stability -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost](https://proceedings.colm.cc/paper_files/paper/2026/hash/4268cf6ba253744befa41ffee5083fa0-Abstract-Conference.html)<br>Yi et al. | COLM 2026 | Samples alternatives at selected turns of a demonstration and rewards functionally equivalent moves when the choice changes the outcome. |  |
| [DRIFT: Decoupled Rollouts and Importance-Weighted Fine-Tuning for Efficient Multi-Turn Optimization](https://proceedings.mlr.press/v306/mu26b.html)<br>Mu et al. | ICML 2026 | Collects trajectories from a fixed reference policy and weights their training examples by return to separate interaction from optimization. | [Code](https://github.com/2020-qqtcg/DRIFT) |
| [Stabilizing Off-Policy Training for Long-Horizon LLM Agents via Turn-Level Importance Sampling and Clipping-Triggered Normalization](https://proceedings.colm.cc/paper_files/paper/2026/hash/708fdc7911f11585ee7161518e509ae6-Abstract-Conference.html)<br>Li et al. | COLM 2026 | Corrects for changes between the policy that collected a trajectory and the one being trained, using turn-level importance weights. | [Code](https://github.com/Cloud0723/SORL) |
| [Tvcache: A Tool-Value Cache for Post-Training LLM Agents](https://proceedings.mlr.press/v306/kumar26d.html)<br>Kumar et al. | ICML 2026 | Reuses tool outputs during RL training when the full call history matches, preserving state across terminal and database interactions. | [Code](https://github.com/TVCache/TVCache) |
| [Elastic Horizon: Discovering the Effective Interaction Frontier in Agentic Reinforcement Learning](https://aclanthology.org/2026.emnlp-main.1693/)<br>Zhang et al. | EMNLP 2026 | Adjusts the maximum number of interactions using the lengths of successful episodes, testing when extra turns stop helping on AppWorld and BFCL. | [Code](https://github.com/junjie-meng/ElasticHorizon) |

<!-- /papers -->

## Contributing

[Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or read the [selection and contribution guide](CONTRIBUTING.md).

## License

The original notes and organization are licensed under [CC BY 4.0](LICENSE). The linked papers, code, models, and datasets retain their own licenses.
