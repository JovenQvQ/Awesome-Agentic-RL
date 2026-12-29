# Awesome Agentic RL

A reading list on **reinforcement learning for language and multimodal agents**. How does an agent learn which action to take next when it can observe the consequences, but the reward may come much later?

Updated 30 December 2026 · <!-- count -->**81 conference papers · 16 surveys**<!-- /count --> · [CSV](papers.csv) · [BibTeX](papers.bib) · [Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml)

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

## 2. Tools, memory, and search

A tool call produces new evidence. The agent must decide when to call, what to retain, and whether it knows enough to stop.

### Tool selection and execution

<!-- papers: Tool selection and execution -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ToolRL: Reward is All Tool Learning Needs](https://proceedings.neurips.cc/paper_files/paper/2025/hash/97c5b2707228e7e3fb67e4ecc2e0e607-Abstract-Conference.html)<br>Qian et al. | NeurIPS 2025 | Varies the granularity and timing of rewards for picking a tool and filling in its arguments, including calls with several parameters. | [Code](https://github.com/qiancheng0/ToolRL) |
| [Synthetic Data Generation and Multi-Step Reinforcement Learning for Reasoning and Tool Use](https://proceedings.colm.cc/paper_files/paper/2025/hash/9b01333262789ea3a65a5fab4c22feae-Abstract-Conference.html)<br>Goldie et al. | COLM 2025 | Splits synthetic tool-use trajectories at each model action so filtering and policy updates can target individual decisions. |  |
| [Nemotron-Research-Tool-N1: Exploring Tool-Using Language Models with Reinforced Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/93b3d975f9a2448964a906199db98a9d-Abstract-Conference.html)<br>Zhang et al. | ICLR 2026 | Tests how far tool calling improves with a binary check on call format and function correctness, without labeled reasoning steps. | [Code](https://github.com/NVlabs/Tool-N1) |
| [Procedure-Aware Reinforcement Learning for Tool-Augmented Large Language Models](https://proceedings.colm.cc/paper_files/paper/2026/hash/774164b966cc277c82a960934445140d-Abstract-Conference.html)<br>Zheng et al. | COLM 2026 | Scores both the order of tool invocations and the final system state, testing whether a correct endpoint hides invalid intermediate steps. |  |
| [ToolOmni: Enabling Open-World Tool Use via Agentic learning with Proactive Retrieval and Grounded Execution](https://aclanthology.org/2026.acl-long.1736/)<br>Huang et al. | ACL 2026 | Learns to retrieve unfamiliar tools and invoke them online, with distinct objectives for finding the right tool and executing it successfully. | [Code](https://github.com/Huangsz2021/ToolOmni) |
| [Robust Tool Use via Fission-GRPO: Learning to Recover from Execution Errors](https://aclanthology.org/2026.acl-long.1880/)<br>Zhang et al. | ACL 2026 | Turns each failed call into a new training problem by adding a diagnostic message and sampling several attempts to recover. | [Code](https://github.com/zxzadm/Fission-GRPO) |
| [ToolOrchestra: Elevating Intelligence via Efficient Model and Tool Orchestration](https://proceedings.mlr.press/v306/su26d.html)<br>Su et al. | ICML 2026 | Trains a small model to delegate work to tools and other models using rewards for correctness, cost, and user preferences. | [Code](https://github.com/NVlabs/ToolOrchestra) |
| [Tool-Star: Empowering Multi-Tool Collaborative Web Agent via Reinforcement Learning](https://doi.org/10.1145/3805712.3809712)<br>Dong et al. | SIGIR 2026 | Combines demonstrations with self-critique and hierarchical rewards to teach a web agent how to coordinate several tools. | [Code](https://github.com/RUC-NLPIR/Tool-Star) |

<!-- /papers -->

### Reasoning with code interpreters

<!-- papers: Reasoning with code interpreters -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ReTool: Reinforcement Learning for Strategic Tool Use in LLMs](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4038c9208dfc22644c60ad39c24e5c53-Abstract-Conference.html)<br>Feng et al. | ICLR 2026 | Starts from examples that mix reasoning and code, then uses final answers to teach the model when to run Python and inspect the result. | [Code](https://github.com/ReTool-RL/ReTool) |
| [Agentic RL Scaling Law: Spontaneous Code Execution for Mathematical Problem Solving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0adea62f2f98c5035aded00d4b2064e6-Abstract-Conference.html)<br>Mai et al. | NeurIPS 2025 | Tracks how often a base model chooses to run Python as RL training progresses without demonstrations of tool use. |  |
| [SimpleTIR: End-to-End Reinforcement Learning for Multi-Turn Tool-Integrated Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e769ec2c2cd99b6ad69c9d75113e386-Abstract-Conference.html)<br>Xue et al. | ICLR 2026 | Excludes trajectories containing turns with neither code nor an answer from gradient updates, while retaining them when estimating advantages. | [Code](https://github.com/ltzheng/SimpleTIR) |
| [THOR: Tool-Integrated Hierarchical Optimization via RL for Mathematical Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/245b7f8357fdc26797ed6714cda5bd94-Abstract-Conference.html)<br>Chang et al. | ICLR 2026 | Rewards both intermediate code generation and the final solution, using interpreter feedback to revise mistakes on math tasks. | [Code](https://github.com/JingMog/THOR) |
| [R1-Code-Interpreter: LLMs Reason with Code via Supervised and Multi-stage Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/90043ebd68500f9efe84fedf860a64f3-Abstract-Conference.html)<br>Chen et al. | ICLR 2026 | Orders tasks by estimated room for improvement as the model learns to issue multiple code queries in one solution. | [Code](https://github.com/yongchao98/R1-Code-Interpreter) |
| [Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://proceedings.colm.cc/paper_files/paper/2026/hash/01977a08d8e76cf4df40b5b57407c9eb-Abstract-Conference.html)<br>Xia et al. | COLM 2026 | Trains a task proposer and a tool-using solver together, so the solver’s changing abilities shape the next set of problems. | [Code](https://github.com/aiming-lab/Agent0) |

<!-- /papers -->

### Memory and context management

<!-- papers: Memory and context management -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5fc8b3bdfbb9167b5144df5d3fae4616-Abstract-Conference.html)<br>Zhou et al. | ICLR 2026 | Trains an agent to merge new observations into a compact running state, discarding details it no longer needs for the task. | [Code](https://github.com/MIT-MI/MEM1) |
| [MemAgent: Reshaping Long-Context LLM with Multi-Conv RL-based Memory Agent](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html)<br>Yu et al. | ICLR 2026 | Reads long documents in chunks and uses RL to learn what to carry forward each time the agent overwrites its memory. | [Code](https://github.com/BytedTsinghua-SIA/MemAgent) |
| [Look Back to Reason Forward: Revisitable Memory for Long-Context LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7e0dc9ccba0f1333be13a3f9dc2b3138-Abstract-Conference.html)<br>Shi et al. | ICLR 2026 | Lets the agent revisit earlier memory entries and combines feedback on those decisions with reward for the final answer. |  |
| [Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning](https://aclanthology.org/2026.acl-long.583/)<br>Yan et al. | ACL 2026 | Uses answer quality to train two policies, one that adds, edits, or deletes memories and another that selects evidence to answer questions. |  |
| [Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management for Large Language Model Agents](https://aclanthology.org/2026.acl-long.981/)<br>Yu et al. | ACL 2026 | Makes short-term and long-term memory operations available to one policy and trains it in stages to decide when to use each. |  |
| [Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6010a57158b77359f5f531d9af69181c-Abstract-Conference.html)<br>Du et al. | ICLR 2026 | Scores the selection of evidence from past conversations on answer accuracy, grounding, and whether the timing of events is consistent. | [Code](https://github.com/Elvin-Yiming-Du/Memory-T1) |
| [Scaling Long-Horizon Agent via Context Folding](https://proceedings.mlr.press/v306/sun26x.html)<br>Sun et al. | ICML 2026 | Lets the agent open a separate context for a subtask and replace it with a summary, rewarding effective decomposition along the way. | [Code](https://github.com/sunnweiwei/FoldAgent) |
| [ContextPilot: Teaching Agents for Proactive Context Management via Fine-grained RL](https://aclanthology.org/2026.emnlp-main.299/)<br>Pan et al. | EMNLP 2026 | Samples alternative context edits at decision points identified by changes in context and uncertainty, then estimates the value of each edit. | [Code](https://github.com/Tencent/ContextPilot) |
| [Experience-Evolving Multi-Turn Tool-Use Agent with Hybrid Episodic–Procedural Memory](https://proceedings.mlr.press/v306/li26bn.html)<br>Li et al. | ICML 2026 | Builds a graph of tool sequences from past successes and uses the context of earlier episodes to guide exploration on new tasks. | [Code](https://github.com/LISijia-dev/H-EPM) |
| [Learning to Remember: End-to-End Training of Memory Agents for Long-Context Reasoning](https://aclanthology.org/2026.emnlp-main.1299/)<br>Zhang et al. | EMNLP 2026 | Trains one policy to maintain a memory bank and answer questions, normalizing rewards separately for different types of interaction. | [Code](https://github.com/ictnlp/unified-memory-agent) |

<!-- /papers -->

**Compare what survives a turn.** MEM1 carries forward a compact state. Memory-R1 changes entries in an external store. Context folding keeps the outcome of a subtask and removes the intermediate trace from the working context.

### Search and retrieval

<!-- papers: Search and retrieval -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://proceedings.colm.cc/paper_files/paper/2025/hash/1377f76686d56439a2bd7a91859972f5-Abstract-Conference.html)<br>Jin et al. | COLM 2025 | Rewards the final answer after multiple searches and masks retrieved text in the loss so the model learns from its own decisions. | [Code](https://github.com/PeterGriffinJin/Search-R1) |
| [ReSearch: Learning to Reason with Search for LLMs via Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7b3a0d3a0864b66f229c0a9c84f9e950-Abstract-Conference.html)<br>Chen et al. | NeurIPS 2025 | Learns when to issue another search and how to use its results on multi-hop questions without labeled reasoning steps. | [Code](https://github.com/Agent-RL/ReCall) |
| [LeTS: Learning to Think-and-Search via Process-and-Outcome Reward Hybridization](https://aclanthology.org/2025.emnlp-main.257/)<br>Zhang et al. | EMNLP 2025 | Blends a score for each reasoning and search step with the final answer reward, without requiring additional manual annotations. | [Code](https://github.com/Cheungki/LeTS) |
| [Information Gain-based Policy Optimization: A Simple and Effective Approach for Multi-Turn Search Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aadaedf7fc275bf68ad217bf1b38626e-Abstract-Conference.html)<br>Wang et al. | ICLR 2026 | Rewards a search turn according to how much it increases the policy’s probability of producing the correct answer. | [Code](https://github.com/GuoqingWang1/IGPO) |
| [Enhancing LLM-based Search Agents via Contribution Weighted Group Relative Policy Optimization](https://aclanthology.org/2026.acl-long.1462/)<br>Wang et al. | ACL 2026 | Uses a judge’s assessment of retrieval utility and reasoning quality to weight each search round’s contribution to the policy update. | [Code](https://github.com/zsxmwjz/CW-GRPO) |
| [CoSearch: Joint Training of Reasoning and Document Ranking via Reinforcement Learning for Agentic Search](https://proceedings.colm.cc/paper_files/paper/2026/hash/a5c47c1b7adf19e8dc633812a4acf6d2-Abstract-Conference.html)<br>Zeng et al. | COLM 2026 | Trains the question-answering agent and document ranker together, grouping similar subqueries to compare rankings across different search paths. | [Code](https://github.com/snap-research/CoSearch) |
| [CuSearch: Curriculum Rollout Sampling via Search Depth for Agentic RAG](https://proceedings.colm.cc/paper_files/paper/2026/hash/3dd7bc009dbdb4f80566575af2ba4f4f-Abstract-Conference.html)<br>Shen et al. | COLM 2026 | Allocates more of a fixed training budget to trajectories with deeper searches, which contain more decisions about retrieval. | [Code](https://github.com/MrToser/CuSearch) |
| [ReSeek: A Self-Correcting Framework for Search Agents with Instructive Rewards](https://proceedings.mlr.press/v306/li26gq.html)<br>Li et al. | ICML 2026 | Adds an action for judging evidence and replanning a failed search, rewarding both factual accuracy and usefulness to the question. | [Code](https://github.com/TencentBAC/ReSeek) |
| [Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning](https://proceedings.mlr.press/v306/luo26c.html)<br>Luo et al. | ICML 2026 | Trains an agent to query a knowledge hypergraph over multiple rounds, using retrieved facts to determine the next search. | [Code](https://github.com/LHRLAB/Graph-R1) |
| [KARL: Reinforcement Learning for LLM Agents on Multi-Turn Knowledge-Intensive Agentic Tasks](https://aclanthology.org/2026.acl-long.2196/)<br>Sun et al. | ACL 2026 | Adds a curiosity reward to encourage the agent to seek missing information as it works through tasks involving structured knowledge. | [Code](https://github.com/THUDM/KARL) |

<!-- /papers -->

**Compare the reward.** Search-R1 scores the final answer. IGPO measures the change in answer probability after an interaction. CoSearch also trains the ranker. When comparing results, check which corpus, retriever, and search budget each agent could use.

### Web and literature research

<!-- papers: Web and literature research -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [PaSa: An LLM Agent for Comprehensive Academic Paper Search](https://aclanthology.org/2025.acl-long.572/)<br>He et al. | ACL 2025 | Trains a paper-search agent on synthetic scholarly queries to decide which searches to run, which papers to read, and which references to keep. | [Code](https://github.com/bytedance/pasa) |
| [PaperSearchQA: Learning to Search and Reason over Scientific Papers with RLVR](https://aclanthology.org/2026.eacl-long.88/)<br>Burgess et al. | EACL 2026 | Trains and evaluates search policies on factual questions over a corpus of 16 million biomedical abstracts. | [Code](https://github.com/jmhb0/PaperSearchQA) |
| [DeepResearcher: Scaling Deep Research via Reinforcement Learning in Real-world Environments](https://aclanthology.org/2025.emnlp-main.22/)<br>Zheng et al. | EMNLP 2025 | Trains on live web searches, using browsing agents to extract evidence from pages that differ in format and reliability. | [Code](https://github.com/GAIR-NLP/DeepResearcher) |
| [WebDancer: Towards Autonomous Information Seeking Agency](https://proceedings.neurips.cc/paper_files/paper/2025/hash/af043aee9cb137785d93195c6cf4cd96-Abstract-Conference.html)<br>Wu et al. | NeurIPS 2025 | Builds a web agent from sampled browsing demonstrations and then uses RL to improve how it gathers information on unfamiliar questions. | [Code](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebDancer) |
| [WebSailor-V2: Bridging the Chasm to Proprietary Agents via Synthetic Data and Scalable Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9760f18785acf535321e50405fd36578-Abstract-Conference.html)<br>Li et al. | ICLR 2026 | Pairs synthetic questions built from a knowledge graph with two training environments, a simulator for iteration and the live web for final training. | [Code](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebSailor-V2) |
| [Unlocking Long-Horizon Agentic Search with Large-Scale End-to-End RL](https://proceedings.iclr.cc/paper_files/paper/2026/hash/af125cae03cf4c7198f93060a7edec1f-Abstract-Conference.html)<br>Gao et al. | ICLR 2026 | Synthesizes questions in two stages and trains one search policy over long runs that allow up to 128 actions. | [Code](https://github.com/inclusionAI/ASearcher) |
| [IterResearch: Rethinking Long-Horizon Agents with Interaction Scaling](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3369a3b268a86804237ef4702ac99ed3-Abstract-Conference.html)<br>Chen et al. | ICLR 2026 | Rebuilds the working context around a running report and discounts rewards to encourage efficient exploration over many searches. | [Code](https://github.com/Chen-GX/IterResearch) |
| [Search Self-Play: Pushing the Frontier of Agent Capability without Supervision](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6ac12f42db406e6be14d669884e73212-Abstract-Conference.html)<br>Lu et al. | ICLR 2026 | Uses the same model to pose verifiable search questions and solve them, increasing difficulty as the solver improves. | [Code](https://github.com/Qwen-Applications/SSP) |
| [Fake It Till You Make It: Training Deep-Search Agents in Synthetic Search Environments](https://aclanthology.org/2026.emnlp-main.928/)<br>Xue et al. | EMNLP 2026 | Constructs tasks and a simulated search engine together so the agent can learn to query and browse entirely within a synthetic web. |  |
| [Chaining the Evidence: Robust Reinforcement Learning for Deep Search Agents with Citation-Aware Rubric Rewards](https://aclanthology.org/2026.acl-long.950/)<br>Zhang et al. | ACL 2026 | Splits a question into checkable subclaims and rewards the agent for connecting them with citations that support each link. |  |
| [DEEPRUBRIC: Evidence-Tree Rubric Supervision for Efficient Reinforcement Learning of Deep Research Agents](https://aclanthology.org/2026.emnlp-main.2267/)<br>Zhu et al. | EMNLP 2026 | Builds a tree of evidence before writing a research question, then uses the resulting evaluation criteria to reward the agent’s report. | [Code](https://github.com/ZMingHang/DeepRubric-Code) |

<!-- /papers -->

## Contributing

[Suggest a paper](https://github.com/Jiangwen-Dong/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or read the [selection and contribution guide](CONTRIBUTING.md).

## License

The original notes and organization are licensed under [CC BY 4.0](LICENSE). The linked papers, code, models, and datasets retain their own licenses.
