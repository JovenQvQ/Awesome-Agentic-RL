# Awesome Agentic RL

A curated guide to **agentic reinforcement learning (RL)** for language and multimodal agents, including **multi-agent reinforcement learning (MARL)**. How does an agent learn when to search again, revise a program, or ask a teammate for help if the reward comes many turns later?

Updated 31 December 2026 · <!-- count -->**300 conference papers · 30 published surveys**<!-- /count --> · [CSV](papers.csv) · [BibTeX](papers.bib) · [Suggest a paper](https://github.com/JovenQvQ/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml)

## Browse by topic

[First reading path](#a-first-reading-path) · **[Multi-agent RL reading path](#multi-agent-rl-reading-path)** · [Compare training signals](#compare-training-signals) · [verl-agent papers](#verl-agent-reading-path) · [Browse by venue and year](VENUES.md) · [Selection criteria](#selection-criteria) · [Contributing](#contributing)

| Area | Topics |
| --- | --- |
| [Surveys](#surveys) | [Training](#surveys-on-agent-training) · [Multi-agent learning](#surveys-on-multi-agent-learning) · [Components and tasks](#surveys-by-component-and-task) |
| [1. Learning from interaction](#1-learning-from-interaction) | [Policies and values](#policies-and-value-functions) · [Reflection and preferences](#reflection-and-preference-learning) · [Credit across turns](#credit-across-turns) · [Rewards](#reward-design) · [Exploration and skills](#exploration-and-skill-reuse) · [Cost and stability](#training-cost-and-stability) |
| [2. Tools, memory, and search](#2-tools-memory-and-search) | [Tool use](#tool-selection-and-execution) · [Code interpreters](#reasoning-with-code-interpreters) · [Memory](#memory-and-context-management) · [Retrieval](#search-and-retrieval) · [Graphs and fact-checking](#graph-retrieval-and-fact-checking) · [Web research](#web-and-literature-research) |
| [3. Computers, code, and perception](#3-computers-code-and-perception) | [Browsers and desktops](#browsers-and-desktops) · [Mobile](#mobile-interfaces) · [Programming](#programming-and-software-engineering) · [Proof assistants](#interactive-theorem-proving) · [Data and SQL](#data-analysis-and-databases) · [Embodied control](#visual-actions-and-embodied-control) · [Image tools](#image-tools-and-multimodal-search) · [Video and audio](#video-and-audio) |
| [4. People and other agents](#4-learning-with-people-and-other-agents) | [Dialogue](#dialogue-and-user-assistance) · [Clarification and help](#clarification-and-expert-help) · [Cooperation](#cooperative-agents) · [Team credit](#team-training-and-credit-assignment) · [Routing](#routing-and-communication) · [Debate](#debate-and-verification) · [Teams using tools](#teams-using-tools) · [Negotiation and social reasoning](#negotiation-and-social-reasoning) · [Strategy and self-play](#strategic-interaction-and-self-play) |
| [5. Environments and evaluation](#5-training-environments-and-evaluation) | [Frameworks](#environments-and-training-frameworks) · [Task generation](#generating-tasks-and-environments) · [Failures and transfer](#training-failures-and-transfer) · [Reliability](#reliability-and-reward-hacking) |
| [6. Multi-agent RL foundations](#6-multi-agent-rl-foundations) | [Policy updates and team credit](#policy-updates-and-team-credit) · [Roles and communication](#roles-and-communication) · [Unfamiliar partners](#coordination-with-unfamiliar-partners) · [Environments](#multi-agent-environments) |

## A first reading path

For an overview, start with [The Landscape of Agentic Reinforcement Learning for LLMs](https://openreview.net/forum?id=RY19y2RI1O). The five papers below trace how a reward at the end of a task can improve the agent’s earlier decisions.

1. **What counts as success?** In [WebShop](https://proceedings.neurips.cc/paper_files/paper/2022/hash/82ad13ec01f9fe44c01cb91814fd7b8c-Abstract-Conference.html), trace how a shopping request becomes a sequence of searches and clicks, then a purchase reward.
2. **What counts as an action?** [ArCHer](https://proceedings.mlr.press/v235/zhou24t.html) estimates the value of a whole utterance and trains a policy that generates it token by token.
3. **Which tokens should the model learn from?** [Search-R1](https://proceedings.colm.cc/paper_files/paper/2025/hash/1377f76686d56439a2bd7a91859972f5-Abstract-Conference.html) lets the model read retrieved passages while excluding those passages from the policy loss.
4. **Which step made a difference?** [GiGPO](https://proceedings.neurips.cc/paper_files/paper/2025/hash/420c9f777c0b4f78d515e53cf74d58b2-Abstract-Conference.html) compares actions taken from the same state across different attempts.
5. **Is the policy using what it sees?** [RAGEN-2](https://proceedings.mlr.press/v306/wang26bn.html) shows why varied reasoning on one input can hide a failure to adapt across inputs.

## Multi-agent RL reading path

**[Multi-agent BibTeX](marl.bib)** · [Surveys](#surveys-on-multi-agent-learning) · [LLM teams](#cooperative-agents) · [Negotiation](#negotiation-and-social-reasoning) · [Self-play](#strategic-interaction-and-self-play) · [Foundations](#6-multi-agent-rl-foundations)

Start with [Gronauer and Diepold](https://doi.org/10.1007/s10462-021-09996-w) for the main training setups or [Yang et al.](https://doi.org/10.1016/j.aiopen.2026.09.001) for LLM teams. Each pair below tackles the same research question in two settings. The last column suggests a comparison to try.

| Research question | Foundational paper | Language agents | What to test |
| --- | --- | --- | --- |
| Who deserves credit for a team win? | [COMA](https://cdn.aaai.org/ojs/11794/11794-13-15322-1-2-20201228.pdf) varies one action while holding teammates’ choices fixed. | [LangMARL](https://aclanthology.org/2026.emnlp-main.1837/) assigns feedback in words to each agent. | Replace one agent’s action, replay the rest of the task, and check whether the feedback predicts the change in outcome. |
| Who needs to hear a message? | [TarMAC](https://proceedings.mlr.press/v97/das19a.html) learns whom to address. | [Agent Q-Mix](https://proceedings.colm.cc/paper_files/paper/2026/hash/6b7eb3627ebe478f4d5233aaff46d480-Abstract-Conference.html) learns a communication graph each round. | Compare targeted messages with broadcasting under the same token budget. |
| Does the listener use the message? | [Lowe et al.](https://doi.org/10.65109/knvj7743) separate what a message reveals from what it changes. | [The Stackelberg Speaker](https://aclanthology.org/2026.acl-long.250/) rewards shifts in likely replies. | Replace the message with one from another game. Measure changes in the listener’s action and the team’s score separately. |
| What keeps joint training stable? | [HAPPO](https://openreview.net/forum?id=EcGGFkNTxdJ) updates agents in sequence. | [TeamTR](https://proceedings.mlr.press/v306/xie26o.html) evaluates each change with the team as updated so far. | Change the update order and track team success after each role learns. |
| Can a policy adapt to an unfamiliar partner? | [Fictitious Co-Play](https://proceedings.neurips.cc/paper_files/paper/2021/hash/797134c3e42371bb4979a462eb2f042a-Abstract.html) trains with partners at different stages of learning. | [One Frozen Simulator Is Not Enough](https://aclanthology.org/2026.emnlp-main.790/) studies overfitting to a simulated user. | Hold out partners as well as tasks and report the drop in success for each. |

**Which component learns?** [AgentPO](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e79a54e19892f7a0b21aa5af3f52b882-Abstract-Conference.html) updates a collaborator while the actor stays frozen. [CREW](https://aclanthology.org/2026.emnlp-main.2052/) shares a policy across agents. [TeamTR](https://proceedings.mlr.press/v306/xie26o.html) updates individual models in sequence. When comparing results, record how many policies changed and how many tokens the whole team used.

## Compare training signals

What the agent sees can differ from what earns it a reward. In RLEF, a programmer can read the results of public tests and revise its code. A hidden test can still rule out the final solution.

| Study | Agent action | What the agent sees | What drives learning |
| --- | --- | --- | --- |
| [WebShop](https://proceedings.neurips.cc/paper_files/paper/2022/hash/82ad13ec01f9fe44c01cb91814fd7b8c-Abstract-Conference.html) | Search, choose options, buy | Results and product pages | How closely the purchase matches the requested item, options, and price |
| [Digi-Q](https://proceedings.iclr.cc/paper_files/paper/2025/hash/519abe71ee55aac4fe821bbd731c6645-Abstract-Conference.html) | Act on an Android screen | The next screen in a recorded interaction | Task completion labels used to learn action values offline |
| [Search-R1](https://proceedings.colm.cc/paper_files/paper/2025/hash/1377f76686d56439a2bd7a91859972f5-Abstract-Conference.html) | Issue a query or answer | Passages from the retriever | Exact match of the final answer, with retrieved tokens masked from the policy loss |
| [RLEF](https://proceedings.mlr.press/v267/gehring25a.html) | Submit or revise code | Public test results | Whether the final program passes all public and private tests |
| [Memory-R1](https://aclanthology.org/2026.acl-long.583/) (memory manager) | Add, edit, delete, or leave memories unchanged | New information and retrieved memories | Whether a frozen answer model gives the right answer after the decision |
| [AgentPRM](https://doi.org/10.1145/3774904.3792551) | Navigate or craft an item | The environment’s response to each action | The final score rewards the whole attempt in proximal policy optimization (PPO). Intermediate scores guide beam search. |
| [EBFS](https://aclanthology.org/2026.emnlp-main.1932/) | Try a proof tactic | Remaining goals or a Lean error | Credit for steps on the proof path, a penalty for the first error, and no score for ambiguous steps |

## Selection criteria

An agent takes an action, observes what changed, and can use that information in a later decision. The papers below train a policy or value function with rewards or preferences, or directly evaluate agents trained this way. We include offline RL and studies that train on individual decisions and test the resulting policy in multi-turn tasks.

For multi-agent systems, we distinguish a learned controller directing fixed workers from several policies learning together. The [foundations section](#6-multi-agent-rl-foundations) includes selected non-language experiments that isolate problems such as team credit, communication, and coordination with unfamiliar partners.

Research papers come from the published proceedings of AAAI, AAMAS, ACL, AISTATS, COLM, CVPR, EACL, EMNLP, ICCV, ICLR, ICML, IJCAI, KDD, NAACL, NeurIPS, SIGIR, and WWW. We label the KDD Applied Data Science and NeurIPS Datasets and Benchmarks tracks. Surveys also include peer-reviewed journal articles, conference survey tracks, and Findings papers. We exclude preprint-only work, workshops, extended abstracts, and acceptance announcements.

Each title links to a publication record or the published paper. Conference years refer to the edition of the event, even when the proceedings appeared later. An **Author version** may differ in title or author list. The [BibTeX file](papers.bib) cites the published version. **Code** can cover part of the system. We label demos, reproductions, follow-up projects, and releases limited to inference or evaluation separately.

## Surveys

Choose a survey on training an agent, learning with other agents, or a specific decision such as which tool to invoke or what to keep in memory.

### Surveys on agent training

<!-- papers: Surveys on agent training -->

| Paper | Venue | What the survey covers | Resources |
| --- | --- | --- | --- |
| [The Landscape of Agentic Reinforcement Learning for LLMs: A Survey](https://openreview.net/forum?id=RY19y2RI1O)<br>Zhang et al. | TMLR 2026 | Explains why delayed rewards and partial observations matter, then maps capabilities such as planning and memory to the tasks that exercise them. | [Author version](https://arxiv.org/abs/2509.02547) · [List](https://github.com/HHHHHejia/Awesome-AgenticLLM-RL-Papers) |
| [A Survey of the Training Process of LLM-Based Agents](https://aclanthology.org/2026.aacl-long.35/)<br>Zhang et al. | AACL-IJCNLP 2026 | Follows a training run from environment design and trajectory collection to the choice of learning signal and policy objective. |  |
| [A Survey on the Optimization of Large Language Model-based Agents](https://doi.org/10.1145/3789261)<br>Du et al. | ACM Computing Surveys 2026 | Compares updates to model weights with changes to prompts and retrieved knowledge, and traces how each approach uses experience. | [Author version](https://arxiv.org/abs/2503.12434) · [List](https://github.com/YoungDubbyDu/Awesome-LLM-Agent-Optimization-Papers) |
| [Survey on Large Language Model-Enhanced Reinforcement Learning: Concept, Taxonomy, and Methods](https://doi.org/10.1109/tnnls.2024.3497992)<br>Cao et al. | IEEE TNNLS 2025 | Shows how language models can interpret observations, design rewards, choose actions, or simulate what the environment will do next. | [Author version](https://arxiv.org/abs/2404.00282) |
| [The Evolving Landscape of LLM- and VLM-Integrated Reinforcement Learning](https://ijcai.org/proceedings/2025/1181)<br>Schoepp et al. | IJCAI 2025 (Survey Track) | Distinguishes three roles a language or vision-language model can play in an RL system by asking whether it acts, plans, or scores behavior. |  |
| [Grounding Open-Domain Knowledge from LLMs to Real-World Reinforcement Learning Tasks: A Survey](https://ijcai.org/proceedings/2025/1198)<br>Yin et al. | IJCAI 2025 (Survey Track) | Compares ways to give an RL agent useful knowledge about its environment, from prompting a language model to adapting it with task experience. |  |
| [A Survey on the Feedback Mechanism of LLM-based AI Agents](https://ijcai.org/proceedings/2025/1175)<br>Liu et al. | IJCAI 2025 (Survey Track) | Compares feedback an agent generates itself with signals from its environment, other agents, and people. | [List](https://github.com/kevinson7515/Agents-Feedback-Mechanisms) |
| [A Survey of Temporal Credit Assignment in Deep Reinforcement Learning](https://openreview.net/forum?id=bNtr6SLgZf)<br>Pignatelli et al. | TMLR 2024 | Compares ways to estimate which earlier actions caused a delayed outcome and how to separate their contribution from chance. | [Author version](https://arxiv.org/abs/2312.01072) |
| [A Survey on Value Alignment in Agentic AI Systems](https://ijcai.org/proceedings/2026/896)<br>Zeng et al. | IJCAI 2026 (Survey Track) | Connects how individual agents learn values through memory and planning with how teams resolve conflicting objectives through communication and RL. | [List](https://github.com/Wei-ZENG1020/Value-Alignment-Agentic-AI-Papers-Survey-Taxonomy) |
| [Beyond Scaling: A Survey of Data-Efficient Learning for LLM Agents](https://ijcai.org/proceedings/2026/893)<br>Wang et al. | IJCAI 2026 (Survey Track) | Organizes ways to learn from fewer real interactions, including augmenting experience, changing the agent’s structure, and reusing prior knowledge. |  |

<!-- /papers -->

### Surveys on multi-agent learning

<!-- papers: Surveys on multi-agent learning -->

| Paper | Venue | What the survey covers | Resources |
| --- | --- | --- | --- |
| [Multi-agent deep reinforcement learning: a survey](https://doi.org/10.1007/s10462-021-09996-w)<br>Gronauer and Diepold | Artificial Intelligence Review 2022 | Compares ways of training multiple agents and the behaviors that emerge when their goals coincide, conflict, or partly overlap. |  |
| [A survey of multi-agent deep reinforcement learning with communication](https://doi.org/10.1007/s10458-023-09633-6)<br>Zhu et al. | JAAMAS 2024 | Organizes communication methods along nine dimensions, including who receives a message and what limits the channel imposes. |  |
| [Communication Alignment in Multi-Agent Systems: From MARL to LLM Agent Communication](https://aclanthology.org/2026.findings-emnlp.332/)<br>Wei et al. | EMNLP 2026 (Findings) | Asks how to tell whether senders and receivers agree on the meaning of a message, from learned communication protocols to language agents. |  |
| [Social Learning through Interactions with Other Agents: A Survey](https://ijcai.org/proceedings/2024/892)<br>Hillier et al. | IJCAI 2024 (Survey Track) | Connects imitation, feedback, and learning through conversation in embodied agents. |  |
| [Large Language Model Based Multi-agents: A Survey of Progress and Challenges](https://ijcai.org/proceedings/2024/890)<br>Guo et al. | IJCAI 2024 (Survey Track) | Maps the broader LLM team literature by environment, agent profiles, communication, and skill acquisition. | [List](https://github.com/taichengguo/LLM_MultiAgents_Survey_Papers) |
| [Generative Multi-Agent Collaboration in Embodied AI: A Systematic Review](https://ijcai.org/proceedings/2025/1190)<br>Wu et al. | IJCAI 2025 (Survey Track) | Surveys how embodied teams share observations, plan together, and incorporate feedback in physical and simulated environments. |  |
| [Toward evolutionary intelligence: A survey of LLM-based agentic systems with multi-agent reinforcement learning](https://doi.org/10.1016/j.aiopen.2026.09.001)<br>Yang et al. | AI Open 2026 | Traces how language models and RL work together in teams, from specifying rewards to jointly adapting the policies of multiple agents. | [List](https://github.com/USC-Melady/LLM-based-Multi-agent-Systems-Learning-Paradigms-Review) |
| [A systematic survey on large-scale multi-agent reinforcement learning: Abstraction, decomposition, and evolution](https://doi.org/10.1016/j.swevo.2026.102529)<br>Zhang et al. | Swarm and Evolutionary Computation 2026 | Groups approaches to large teams by what they simplify, how they split the task, and how populations evolve. |  |
| [From individual decisions to team emergence: a survey on explainable cooperative multi-agent reinforcement learning](https://doi.org/10.1007/s10462-026-11598-3)<br>Sheng et al. | Artificial Intelligence Review 2026 | Examines how explanations of individual choices relate to collective behavior in cooperative teams. |  |

<!-- /papers -->

### Surveys by component and task

<!-- papers: Surveys by component and task -->

| Paper | Venue | What the survey covers | Resources |
| --- | --- | --- | --- |
| [A Comprehensive Survey of Process Reward Models: Data Generation, Model Construction, and Usage](https://aclanthology.org/2026.acl-long.163/)<br>Zheng et al. | ACL 2026 | Connects the labels used to train step evaluators with two uses of their scores, guiding search at inference time and supplying rewards during training. | [List](https://github.com/despzcm/Survey-of-Process-Reward-Model) |
| [Tool Learning with Foundation Models](https://doi.org/10.1145/3704435)<br>Qin et al. | ACM Computing Surveys 2025 | Breaks tool use into understanding a request, decomposing it, and selecting tools, then examines how training transfers to unfamiliar tools. | [Author version](https://arxiv.org/abs/2304.08354) |
| [A Survey of Large Language Model-Based Search Agents](https://aclanthology.org/2026.acl-long.374/)<br>Xi et al. | ACL 2026 | Compares how search agents interpret a request, plan repeated retrieval, and evaluate the evidence they collect. | [List](https://github.com/YunjiaXi/Awesome-Search-Agent-Papers) |
| [OS Agents: A Survey on MLLM-based Agents for Computer, Phone and Browser Use](https://aclanthology.org/2025.acl-long.369/)<br>Hu et al. | ACL 2025 | Maps the models and interfaces used to observe screens and take actions across computers, phones, and browsers. | [List](https://github.com/OS-Agent-Survey/OS-Agent-Survey) |
| [Reward Engineering for Software Tasks: A Survey of Reinforcement Learning Approaches](https://aclanthology.org/2026.findings-emnlp.1446/)<br>Rayhanul Masud et al. | EMNLP 2026 (Findings) | Compares compiler output, tests, coverage, and learned preferences as rewards for code generation and repair. |  |
| [A Survey on Deep Learning for Theorem Proving](https://proceedings.colm.cc/paper_files/paper/2024/hash/1e680f115a22d60cbc228a0c6dae5936-Abstract-Conference.html)<br>Li et al. | COLM 2024 | Separates choosing premises, proposing individual proof steps, and searching for a complete proof, with datasets and metrics for each task. | [List](https://github.com/zhaoyu-li/DL4TP) |
| [Reinforcement Learning for Multimodal Foundation Models: A Survey](https://doi.org/10.1145/3837760)<br>Wu et al. | ACM Computing Surveys 2026 | Relates the choice of reward and policy optimizer to evaluation in multimodal models, including vision-language-action policies. | [Author version](https://arxiv.org/abs/2508.08189) · [List](https://github.com/weijiawu/Awesome-RL-for-Multimodal-Foundation-Models) |
| [From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms](https://aclanthology.org/2026.findings-acl.2069/)<br>Luo et al. | ACL 2026 (Findings) | Distinguishes saving raw trajectories, reflecting on them, and extracting reusable experience for later tasks. | [List](https://github.com/FeishuLuo/Evolving-LLM-Agent-Memory-Survey) |
| [Context Compression for LLM Agents: A Survey of Methods, Failure Modes, and Evaluation](https://aclanthology.org/2026.emnlp-main.2396/)<br>Wang et al. | EMNLP 2026 | Separates poor timing of a compression decision from information lost during compression and failures to recover retained evidence. | [List](https://github.com/YerbaPage/Awesome-Agent-Context-Compression) |
| [A Survey on Evaluation of LLM-based Agents](https://aclanthology.org/2026.findings-acl.1330/)<br>Yehudai et al. | ACL 2026 (Findings) | Compares domain-specific and general agent evaluations, highlighting what task success alone misses about cost, safety, and robustness. | [List](https://github.com/Asaf-Yehudai/LLM-Agent-Evaluation-Survey) |
| [Procedural Blind Spots in Agent Evaluation: A Survey, Coverage Analysis, and New Missions for NLP](https://aclanthology.org/2026.findings-emnlp.1162/)<br>Cao et al. | EMNLP 2026 (Findings) | Asks whether a successful agent followed the required procedure and whether its claims to the user match the actions it actually took. |  |

<!-- /papers -->

[Back to topics](#browse-by-topic)

## 1. Learning from interaction

An action can span several tokens. A subgoal can span several actions. The methods below differ in which of those units they score, and how they use the score to update the policy.

### Policies and value functions

<!-- papers: Policies and value functions -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Keep CALM and Explore: Language Models for Action Generation in Text-based Games](https://aclanthology.org/2020.emnlp-main.704/)<br>Yao et al. | EMNLP 2020 | Uses a language model trained on human play to propose commands, then lets an RL agent rank them by expected game reward. | [Code](https://github.com/princeton-nlp/calm-textgame) |
| [Grounding Large Language Models in Interactive Environments with Online Reinforcement Learning](https://proceedings.mlr.press/v202/carta23a.html)<br>Carta et al. | ICML 2023 | GLAM updates a language model as it navigates a text environment and tests which skills transfer to unfamiliar instructions and goals. | [Code](https://github.com/flowersteam/Grounding_LLMs_with_online_RL) |
| [True Knowledge Comes from Practice: Aligning Large Language Models with Embodied Environments via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2024/hash/ee60f53717bd9c2abdcca66dfbec65da-Abstract-Conference.html)<br>Tan et al. | ICLR 2024 | TWOSOME scores valid actions in an embodied environment and trains small adapters shared by the language model’s actor and critic. | [Code](https://github.com/WeihaoTan/TWOSOME) |
| [Fine-Tuning Large Vision-Language Models as Decision-Making Agents via Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c848b7d3adc08fcd0bf1df3101ba6728-Abstract-Conference.html)<br>Zhai et al. | NeurIPS 2024 | RL4VLM turns a vision-language model’s text into executable actions and fine-tunes the model on task rewards from the environment. | [Code (archived)](https://github.com/RL4VLM/RL4VLM) |
| [ArCHer: Training Language Model Agents via Hierarchical Multi-Turn RL](https://proceedings.mlr.press/v235/zhou24t.html)<br>Zhou et al. | ICML 2024 | Learns a value function over complete utterances from past interactions and uses it to update the policy that generates individual tokens. | [Code](https://github.com/YifeiZhou02/ArCHer) |
| [Language Model Adaption for Reinforcement Learning with Natural Language Action Space](https://aclanthology.org/2024.acl-long.89/)<br>Wang et al. | ACL 2024 | MIPO adapts the language model’s prior over actions as the agent explores, narrowing the choice of commands in TextWorld cooking games. | [Code](https://github.com/PKU-RL/MIPO) |
| [Reinforcing LLM Agents via Policy Optimization with Action Decomposition](https://proceedings.neurips.cc/paper_files/paper/2024/hash/bc09efb501c801ed92e181e26a885c2d-Abstract-Conference.html)<br>Wen et al. | NeurIPS 2024 | POAD breaks each action into tokens and propagates credit both within an action and across later decisions. | [Code](https://github.com/morning9393/ADRL) |
| [Retrospex: Language Agent Meets Offline Reinforcement Learning Critic](https://aclanthology.org/2024.emnlp-main.268/)<br>Xiang et al. | EMNLP 2024 | Trains a critic on past interactions and combines its action values with language model probabilities to choose the next move. | [Code](https://github.com/Yufei-Xiang/Retrospex) |
| [Divide and Conquer: Grounding LLMs as Efficient Decision-Making Agents via Offline Hierarchical Reinforcement Learning](https://proceedings.mlr.press/v267/hu25q.html)<br>Hu et al. | ICML 2025 | GLIDER learns a planner from logged trajectories and trains a controller to execute its instructions in ScienceWorld and ALFWorld. | [Code](https://github.com/NJU-RL/GLIDER) |
| [HiPER: Hierarchical Plan–Execute RL for Multi-Turn LLM Agents](https://proceedings.mlr.press/v306/peng26h.html)<br>Peng et al. | ICML 2026 | Trains an agent to keep or switch subgoals across turns and assigns separate credit to subgoal transitions and individual actions. | [Code](https://github.com/JonP07/HiPER-agent) |
| [Self-evolving LLM agents with in-distribution Optimization](https://proceedings.mlr.press/v306/zhang26au.html)<br>Zhang et al. | ICML 2026 | Q-Evolve trains a critic on demonstrations and the agent’s own attempts. It uses the critic’s step rewards to improve the policy on interactive tasks. |  |

<!-- /papers -->

### Reflection and preference learning

<!-- papers: Reflection and preference learning -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Retroformer: Retrospective Large Language Agents with Policy Gradient Optimization](https://proceedings.iclr.cc/paper_files/paper/2024/hash/29f421fbdcc82aeb349d784d3aaccdb3-Abstract-Conference.html)<br>Yao et al. | ICLR 2024 | Uses policy gradients to train a second model to explain earlier failures and revise the prompt for the agent’s next attempt. | [Code](https://github.com/weirayao/Retroformer) |
| [Reflect-RL: Two-Player Online RL Fine-Tuning for LMs](https://aclanthology.org/2024.acl-long.56/)<br>Zhou et al. | ACL 2024 | Keeps a reflection model fixed while training an action policy online to use its advice after mistakes. | [Code](https://github.com/zhourunlong/Reflect-RL) |
| [Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://proceedings.neurips.cc/paper_files/paper/2024/hash/639d992f819c2b40387d4d5170b8ffd7-Abstract-Conference.html)<br>Qu et al. | NeurIPS 2024 | RISE weights sequences of attempts by reward and tests whether a model learns to correct its earlier answers across turns. | [Code](https://github.com/cmu-mind/RISE) |
| [Direct Multi-Turn Preference Optimization for Language Agents](https://aclanthology.org/2024.emnlp-main.138/)<br>Shi et al. | EMNLP 2024 | DMPO learns from preferences over complete interactions and accounts for differences in trajectory length within each pair. | [Code](https://github.com/swt-user/DMPO) |
| [EPO: Hierarchical LLM Agents with Environment Preference Optimization](https://aclanthology.org/2024.emnlp-main.367/)<br>Zhao et al. | EMNLP 2024 | Uses visual and textual feedback from a simulated household to rank both proposed subgoals and the actions that carry them out. | [Code](https://github.com/kevinz8866/EPO) |

<!-- /papers -->

**Which model learns from a mistake?** In Retroformer, the model that writes the reflection learns to give better advice. In Reflect-RL, the reflection model stays fixed while the policy learns how to use its advice.

### Credit across turns

<!-- papers: Credit across turns -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Watch Every Step! LLM Agent Learning via Iterative Step-level Process Refinement](https://aclanthology.org/2024.emnlp-main.93/)<br>Xiong et al. | EMNLP 2024 | IPR samples continuations from steps in a demonstration and uses their returns to compare the agent’s actions with the expert’s. | [Code](https://github.com/WeiminXiong/IPR) |
| [Group-in-Group Policy Optimization for LLM Agent Training](https://proceedings.neurips.cc/paper_files/paper/2025/hash/420c9f777c0b4f78d515e53cf74d58b2-Abstract-Conference.html)<br>Feng et al. | NeurIPS 2025 | GiGPO compares whole episodes, then groups actions taken from the same state across episodes to estimate which choices helped locally. | [Code](https://github.com/langfengQ/verl-agent) |
| [Hierarchy-of-Groups Policy Optimization for Long-Horizon Agentic Tasks](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2e7eb932f93d5db3b61c7a001e72fd0f-Abstract-Conference.html)<br>He et al. | ICLR 2026 | HGPO groups steps by shared history to distinguish actions taken after different paths lead to similar observations. | [Code](https://github.com/langfengQ/verl-agent/tree/master/recipe/hgpo) |
| [Beyond Trajectory-Level Attribution: Graph-Based Credit Assignment for Agentic Reinforcement Learning](https://proceedings.mlr.press/v306/cheng26e.html)<br>Cheng et al. | ICML 2026 | GraphGPO merges sampled trajectories into a graph and credits a transition when it shortens the estimated distance to the goal. | [Code](https://github.com/langfengQ/verl-agent/tree/master/recipe/GraphGPO) |
| [Milestone-Guided Policy Learning for Long-Horizon Language Agents](https://proceedings.mlr.press/v306/wang26jm.html)<br>Wang et al. | ICML 2026 | BEACON divides an attempt at task milestones and estimates advantages for both individual segments and the full trajectory. | [Code](https://github.com/ZJU-REAL/BEACON) |
| [Tree Search for LLM Agent Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8c7304e77c832ddc70075dfee081ca6c-Abstract-Conference.html)<br>Ji et al. | ICLR 2026 | Tree-GRPO shares prefixes in a search tree and compares the outcomes of different continuations to score individual decisions. | [Code](https://github.com/AMAP-ML/Tree-GRPO) |
| [Agentic Reinforcement Learning with Implicit Step Rewards](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d1e6739f319be4ba8e748cc05f23bba1-Abstract-Conference.html)<br>Liu et al. | ICLR 2026 | iStar alternates policy updates with training a preference model to supply action rewards without explicit step labels. | [Code](https://github.com/Tongyi-ConvAI/Qwen-Character/tree/main/CharacterRL-iStar) |
| [From Outcomes to Actions: Leveraging Hindsight for Long-Horizon Language Agent Training](https://proceedings.mlr.press/v306/jiang26y.html)<br>Jiang et al. | ICML 2026 | HPO compares the policy’s distribution over intentions with one inferred in hindsight to estimate how much each action mattered. | [Code](https://github.com/Jiangzs1028/hpo) |
| [When Denser Credit Is Not Enough: Evidence-Calibrated Policy Optimization for Long-Horizon LLM Agent Training](https://aclanthology.org/2026.emnlp-main.172/)<br>Li et al. | EMNLP 2026 | ECPO reduces the weight of local credit estimates when an action is rare or repeated trials of it produce inconsistent outcomes. | [Code](https://github.com/AgentQ0/ECPO) |
| [TRACE-GRPO: Teacher-Refined Advantage Credit Estimation for Long-Horizon Agentic RL](https://aclanthology.org/2026.emnlp-main.1522/)<br>Liu et al. | EMNLP 2026 | Uses a teacher’s critique to redistribute credit across turns and tokens, including when all sampled episodes receive the same reward. | [Code](https://github.com/Lau-Jonathan/TRACE-GRPO) |

<!-- /papers -->

### verl-agent reading path

The [verl-agent project](https://github.com/langfengQ/verl-agent#awesome-work-powered-by-verl-agent--gigpo) brings together several ways to learn from long interactions. For background, read [the survey on temporal credit assignment](https://openreview.net/forum?id=bNtr6SLgZf). For a comparison with the state-based methods below, [BEACON](https://proceedings.mlr.press/v306/wang26jm.html) groups steps by task milestones.

| Research question | What to compare |
| --- | --- |
| How can we compare actions when a state recurs? | [GiGPO](https://proceedings.neurips.cc/paper_files/paper/2025/hash/420c9f777c0b4f78d515e53cf74d58b2-Abstract-Conference.html) groups actions by state. [HGPO](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2e7eb932f93d5db3b61c7a001e72fd0f-Abstract-Conference.html) accounts for history. [GraphGPO](https://proceedings.mlr.press/v306/cheng26e.html) joins paths into a graph. |
| When should an agent learn from its own experience? | [Early Experience](https://proceedings.mlr.press/v306/zhang26m.html) uses the states reached by the agent. [SPEAR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html) gradually shifts from exploration to replaying successful attempts. |
| Can intermediate feedback improve recovery? | [RLVMR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/baa41b7368408670c6a14e06a04420d9-Abstract-Conference.html) checks reasoning steps. [UI-S1](https://aclanthology.org/2026.acl-long.428/), published as *Experience-driven Multi-turn Reinforcement Learning for GUI Agents*, can recover from a mismatch by replaying an expert action. |
| What if the history gets too long? | [AgentOCR](https://aclanthology.org/2026.acl-long.230/) learns how much to compress a visual record. Compare [Agent-Omit](https://proceedings.mlr.press/v306/ning26a.html), which learns which parts to drop. |

**From turns to teammates.** In a team, the same reward may have a different meaning for a planner and an executor. [Dr. MAS](https://github.com/langfengQ/DrMAS) normalizes advantages separately for each agent. Its [NeurIPS 2026 program entry](https://neurips.cc/virtual/2026/poster/151327) and the [OpenManus-RL framework](https://github.com/OpenManus/OpenManus-RL) are resources outside the publication counts. See the [multi-agent reading path](#multi-agent-rl-reading-path) for published comparisons.

### Reward design

<!-- papers: Reward design -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ARIA: Training Language Agents with Intention-driven Reward Aggregation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9e13188461115e17a4e719d5c00cb35d-Abstract-Conference.html)<br>Yang et al. | NeurIPS 2025 | Clusters utterances by intent so that different phrasings of a negotiation move or question can share reward information. | [Code](https://github.com/rhyang2021/ARIA) |
| [ResT: Reshaping Token-Level Policy Gradients for Tool-Use Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8730837e119f6b5d1b25f6da1dc2c28a-Abstract-Conference.html)<br>Lin et al. | ICLR 2026 | Splits tool calls into individual training steps, reweights token gradients by entropy, and tests transfer to multi-turn tool use. | [Code](https://github.com/1229095296/ResT_Tool_use_LLM) |
| [AgentPRM: Process Reward Models for LLM Agents via Step-Wise Promise and Progress](https://doi.org/10.1145/3774904.3792551)<br>Xi et al. | WWW 2026 | Estimates success and progress at each step for beam search. Only the final score rewards a full PPO trajectory on BabyAI and TextCraft. | [Author version](https://arxiv.org/abs/2511.08325) |
| [RLVMR: Reinforcement Learning with Verifiable Meta-Reasoning Rewards for Robust Long-Horizon Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/baa41b7368408670c6a14e06a04420d9-Abstract-Conference.html)<br>Zhang et al. | ICLR 2026 | Combines task rewards with rule-based checks on tagged planning, exploration, and reflection steps in ALFWorld and ScienceWorld. | [Code](https://github.com/Tencent/digitalhuman/tree/main/RLVMR) |
| [SOAR: Supervision from Observation for Agentic Reinforcement Learning](https://aclanthology.org/2026.acl-long.1624/)<br>Li et al. | ACL 2026 | Trains on the observations that follow an action, giving greater weight to tool responses when the agent was confident in its choice. | [Code](https://github.com/Mimasss2/SOAR) |
| [GLARE: Scalable Neuro-Symbolic Reward Shaping for LLM Agents via Group-Level Automata](https://proceedings.mlr.press/v306/yan26k.html)<br>Yan et al. | ICML 2026 | Converts events in ALFWorld into logical conditions and rewards progress as the agent satisfies them in sequence. | [Code](https://github.com/USTC-AIR-Lab/GLARE) |
| [Towards Pareto-Optimal Tool-Integrated Agents with Pareto Ranking Policy Optimization](https://proceedings.mlr.press/v306/li26es.html)<br>Li et al. | ICML 2026 | ParetoPO adjusts reward weights during training to explore trade-offs between answer accuracy and the cost of using tools. |  |
| [ArenaRL: Scaling RL for Open-Ended Agents via Tournament-based Relative Ranking](https://proceedings.mlr.press/v306/zhang26r.html)<br>Zhang et al. | ICML 2026 | Runs pairwise tournaments among candidate trajectories to turn rubric judgments into relative rewards for open-ended tasks. | [Code](https://github.com/Alibaba-NLP/qqr) |

<!-- /papers -->

### Exploration and skill reuse

<!-- papers: Exploration and skill reuse -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Do Embodied Agents Dream of Pixelated Sheep: Embodied Decision Making using Language Guided World Modelling](https://proceedings.mlr.press/v202/nottingham23a.html)<br>Nottingham et al. | ICML 2023 | DECKARD uses experience in Minecraft to correct a sequence of crafting goals proposed by a language model and learn a policy for each goal. | [Code](https://github.com/DeckardAgent/deckard) |
| [Towards Efficient Online Tuning of VLM Agents via Counterfactual Soft Reinforcement Learning](https://proceedings.mlr.press/v267/feng25n.html)<br>Feng et al. | ICML 2025 | CoSo tests which tokens change an executable action when replaced, then focuses exploration on those tokens in device control and games. | [Code](https://github.com/langfengQ/CoSo) |
| [Agentic Reinforced Policy Optimization](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1c58e53bdf1fb045440256fd567531ae-Abstract-Conference.html)<br>Dong et al. | ICLR 2026 | ARPO branches a trajectory when uncertainty rises after a tool response, then compares the alternative continuations. | [Code](https://github.com/RUC-NLPIR/ARPO) |
| [SPARK: Strategic Policy-Aware Exploration via Dynamic Branching for Long-Horizon Agentic Learning](https://aclanthology.org/2026.acl-long.1100/)<br>Wu et al. | ACL 2026 | Uses the policy’s own signals to spend a limited sampling budget on alternative actions at critical decisions. | [Code](https://github.com/jinyangwu/SPARK) |
| [When Instinct Guides and Insight Grounds: Staged RL Training for LLM Agents](https://doi.org/10.1609/aaai.v40i41.40794)<br>Zhang and Zhang | AAAI 2026 | ActRe starts with actions before explanations to encourage exploration, then restores reasoning before action on ALFWorld and WebShop. |  |
| [Agent Learning via Early Experience](https://proceedings.mlr.press/v306/zhang26m.html)<br>Zhang et al. | ICML 2026 | Uses future states to train without rewards, then tests whether this experience gives agents a better starting point for RL on tasks such as ALFWorld. | [Reproduction](https://github.com/OSU-NLP-Group/EarlyExperience) |
| [T²PO: Uncertainty-Guided Exploration Control for Stable Multi-Turn Agentic Reinforcement Learning](https://proceedings.mlr.press/v306/wang26ah.html)<br>Wang et al. | ICML 2026 | Monitors changes in uncertainty to intervene during reasoning and resample turns that yield little new information. | [Code](https://github.com/WillDreamer/T2PO) |
| [Meta-RL Induces Exploration in Language Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/06c6b876c4890d4d57442365d7e6d864-Abstract-Conference.html)<br>Jiang et al. | ICLR 2026 | LaMer optimizes reward across episodes so an agent can explore on early attempts and use feedback from them on later attempts. | [Code](https://github.com/mlbio-epfl/LaMer) |
| [Learn the Ropes, Then Trust the Wins: Self-imitation with Progressive Exploration for Agentic Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html)<br>Qin et al. | ICLR 2026 | SPEAR encourages tool interaction early in training and gradually shifts toward replaying the agent’s own successes. | [Code](https://github.com/TencentYoutuResearch/SPEAR) |
| [Reinforcement Learning for Self-Improving Agent with Skill Library](https://aclanthology.org/2026.acl-long.69/)<br>Wang et al. | ACL 2026 | SAGE trains on chains of related tasks so a skill written during one episode can earn credit through its use in later ones. | [Code (archived)](https://github.com/amazon-science/SAGE) |
| [Dynamic Dual-Granularity Skill Bank for Agentic RL](https://aclanthology.org/2026.emnlp-main.491/)<br>Tu et al. | EMNLP 2026 | D2Skill compares runs with and without retrieved skills to learn which task plans and step-level corrections help. | [Code](https://github.com/TU2021/D2Skill-AgenticRL) |
| [Skill Reuse as Compression in Agentic RL](https://aclanthology.org/2026.emnlp-main.821/)<br>Xu et al. | EMNLP 2026 | ReuseRL builds a dictionary from successful trajectories and rewards agents for solving new tasks with short sequences of reusable skills. | [Code](https://github.com/ARC-ASU/ReuseRL) |

<!-- /papers -->

### Training cost and stability

<!-- papers: Training cost and stability -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost](https://proceedings.colm.cc/paper_files/paper/2026/hash/4268cf6ba253744befa41ffee5083fa0-Abstract-Conference.html)<br>Yi et al. | COLM 2026 | Samples alternatives at difficult turns in a demonstration and rewards moves that serve the same function as the demonstrated action. |  |
| [DRIFT: Decoupled Rollouts and Importance-Weighted Fine-Tuning for Efficient Multi-Turn Optimization](https://proceedings.mlr.press/v306/mu26b.html)<br>Mu et al. | ICML 2026 | Collects trajectories from a fixed reference policy and weights their training examples by return to separate interaction from optimization. | [Code](https://github.com/2020-qqtcg/DRIFT) |
| [Stabilizing Off-Policy Training for Long-Horizon LLM Agents via Turn-Level Importance Sampling and Clipping-Triggered Normalization](https://proceedings.colm.cc/paper_files/paper/2026/hash/708fdc7911f11585ee7161518e509ae6-Abstract-Conference.html)<br>Li et al. | COLM 2026 | SORL uses turn-level importance weights to correct for changes between the policy that collected a trajectory and the one being trained. |  |
| [Toward Generalized Web Agent Training: A Deep Dive into Entropy-Balanced Reinforcement Learning](https://doi.org/10.1145/3774904.3792301)<br>Dong et al. | WWW 2026 | AEPO uses uncertainty to budget extra branches during web search and adjust how much the policy learns from high-entropy tokens. | [Author version](https://arxiv.org/abs/2510.14545) · [Code](https://github.com/RUC-NLPIR/ARPO/tree/main/AEPO) |
| [Tvcache: A Tool-Value Cache for Post-Training LLM Agents](https://proceedings.mlr.press/v306/kumar26d.html)<br>Kumar et al. | ICML 2026 | Reuses tool outputs during RL training when the full call history matches, preserving state across terminal and database interactions. | [Code](https://github.com/TVCache/TVCache) |
| [Elastic Horizon: Discovering the Effective Interaction Frontier in Agentic Reinforcement Learning](https://aclanthology.org/2026.emnlp-main.1693/)<br>Zhang et al. | EMNLP 2026 | Adjusts the maximum number of interactions using the lengths of successful episodes, testing when extra turns stop helping on AppWorld and BFCL. | [Code](https://github.com/junjie-meng/ElasticHorizon) |

<!-- /papers -->

[Back to topics](#browse-by-topic)

## 2. Tools, memory, and search

A tool call produces new evidence. The agent must decide when to call, what to retain, and whether it knows enough to stop.

### Tool selection and execution

<!-- papers: Tool selection and execution -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ToolPlanner: A Tool Augmented LLM for Multi Granularity Instructions with Path Planning and Feedback](https://aclanthology.org/2024.emnlp-main.1018/)<br>Wu et al. | EMNLP 2024 | Trains a tool planner with separate feedback on task completion and whether the chosen sequence of calls follows the user’s instructions. | [Code](https://github.com/XiaoMi/toolplanner) |
| [ToolRL: Reward is All Tool Learning Needs](https://proceedings.neurips.cc/paper_files/paper/2025/hash/97c5b2707228e7e3fb67e4ecc2e0e607-Abstract-Conference.html)<br>Qian et al. | NeurIPS 2025 | Tests how rewards for choosing a tool and supplying its arguments affect multi-turn performance after training on individual calls. | [Code](https://github.com/qiancheng0/ToolRL) |
| [Synthetic Data Generation and Multi-Step Reinforcement Learning for Reasoning and Tool Use](https://proceedings.colm.cc/paper_files/paper/2025/hash/9b01333262789ea3a65a5fab4c22feae-Abstract-Conference.html)<br>Goldie et al. | COLM 2025 | SWiRL splits synthetic tool-use trajectories at each model action so filtering and policy updates can target individual decisions. |  |
| [Procedure-Aware Reinforcement Learning for Tool-Augmented Large Language Models](https://proceedings.colm.cc/paper_files/paper/2026/hash/774164b966cc277c82a960934445140d-Abstract-Conference.html)<br>Zheng et al. | COLM 2026 | Scores both the order of tool invocations and the final system state, testing whether a correct endpoint hides invalid intermediate steps. |  |
| [ToolOmni: Enabling Open-World Tool Use via Agentic learning with Proactive Retrieval and Grounded Execution](https://aclanthology.org/2026.acl-long.1736/)<br>Huang et al. | ACL 2026 | Learns to retrieve unfamiliar tools and invoke them online, with distinct objectives for finding the right tool and executing it successfully. | [Code](https://github.com/Huangsz2021/ToolOmni) |
| [Robust Tool Use via Fission-GRPO: Learning to Recover from Execution Errors](https://aclanthology.org/2026.acl-long.1880/)<br>Zhang et al. | ACL 2026 | Turns each failed call into a new training problem by adding a diagnostic message and sampling several attempts to recover. | [Code](https://github.com/zxzadm/Fission-GRPO) |
| [DeepTravel: An End-to-End Agentic Reinforcement Learning Framework for Autonomous Travel Planning Agents](https://doi.org/10.1145/3770855.3818359)<br>Ning et al. | KDD 2026 (Applied Data Science) | Trains a travel planner in a sandbox, checking whether the itinerary is feasible and matching each stop against results from transport and hotel searches. | [Author version](https://arxiv.org/abs/2509.21842) |
| [ToolOrchestra: Elevating Intelligence via Efficient Model and Tool Orchestration](https://proceedings.mlr.press/v306/su26d.html)<br>Su et al. | ICML 2026 | Trains a small model to delegate work to tools and other models using rewards for correctness, cost, and user preferences. | [Code](https://github.com/NVlabs/ToolOrchestra) |
| [Conformal Constrained Policy Optimization for Cost-Effective LLM Agents](https://doi.org/10.1609/aaai.v40i30.39739)<br>Si et al. | AAAI 2026 | CCPO learns when to accept a base model’s answer, use a guide model’s answer, or pay for another round under a reliability constraint. | [Author version](https://arxiv.org/abs/2511.11828) |
| [Tool-Star: Empowering Multi-Tool Collaborative Web Agent via Reinforcement Learning](https://doi.org/10.1145/3805712.3809712)<br>Dong et al. | SIGIR 2026 | Combines demonstrations with self-critique and hierarchical rewards to teach a web agent how to coordinate several tools. | [Author version](https://arxiv.org/abs/2505.16410) · [Code](https://github.com/RUC-NLPIR/Tool-Star) |

<!-- /papers -->

### Reasoning with code interpreters

<!-- papers: Reasoning with code interpreters -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ReTool: Reinforcement Learning for Strategic Tool Use in LLMs](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4038c9208dfc22644c60ad39c24e5c53-Abstract-Conference.html)<br>Feng et al. | ICLR 2026 | Starts from examples that mix reasoning and code, then uses final answers to teach the model when to run Python and inspect the result. | [Evaluation code](https://github.com/ReTool-RL/ReTool) |
| [Agentic RL Scaling Law: Spontaneous Code Execution for Mathematical Problem Solving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0adea62f2f98c5035aded00d4b2064e6-Abstract-Conference.html)<br>Mai et al. | NeurIPS 2025 | ZeroTIR tracks how often a base model learns to run Python during RL training without demonstrations of tool use. | [Code](https://github.com/yyht/openrlhf_async_pipline) |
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
| [Mem-T: Densifying Rewards for Long-Horizon Memory Agents](https://proceedings.mlr.press/v306/yue26b.html)<br>Yue et al. | ICML 2026 | MoT-GRPO propagates answer rewards through a tree of memory operations to identify which earlier writes and updates helped retrieval. | [Inference code](https://github.com/yanweiyue/Mem-T) |
| [Look Back to Reason Forward: Revisitable Memory for Long-Context LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7e0dc9ccba0f1333be13a3f9dc2b3138-Abstract-Conference.html)<br>Shi et al. | ICLR 2026 | ReMemR1 lets the agent revisit earlier memory entries and combines feedback on those decisions with reward for the final answer. | [Code](https://github.com/syr-cn/ReMemR1) |
| [Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning](https://aclanthology.org/2026.acl-long.583/)<br>Yan et al. | ACL 2026 | Trains a memory manager to add, edit, delete, or leave memories unchanged. A separately trained answer agent selects relevant entries before answering. | [Code](https://github.com/yansikuan/memory-r1) |
| [Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management for Large Language Model Agents](https://aclanthology.org/2026.acl-long.981/)<br>Yu et al. | ACL 2026 | AgeMem trains a single policy in stages to decide when to use short-term and long-term memory operations. | [Code](https://github.com/y1y5/AgeMem) |
| [Scaling Long-Horizon Agent via Context Folding](https://proceedings.mlr.press/v306/sun26x.html)<br>Sun et al. | ICML 2026 | Lets the agent open a separate context for a subtask and replace it with a summary, rewarding effective decomposition along the way. | [Code](https://github.com/sunnweiwei/FoldAgent) |
| [Sculptor: Empowering LLMs with Cognitive Agency via Active Context Management](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f9155a06ba1b20e40c38bf8541db456f-Abstract-Conference.html)<br>Li et al. | ICLR 2026 | Trains a model to split, hide, restore, summarize, and search its own context as new evidence changes what it needs to remember. | [Follow-up](https://github.com/Mor-Li/sculptor) |
| [ContextPilot: Teaching Agents for Proactive Context Management via Fine-grained RL](https://aclanthology.org/2026.emnlp-main.299/)<br>Pan et al. | EMNLP 2026 | Samples alternative context edits at decision points identified by changes in context and uncertainty, then estimates the value of each edit. | [Code](https://github.com/Tencent/ContextPilot) |
| [Agent-Omit: Adaptive Context Omission for Efficient LLM Agents](https://proceedings.mlr.press/v306/ning26a.html)<br>Ning et al. | ICML 2026 | Learns when to drop a thought or an observation from the next turn’s context and measures the trade-off between token use and task success. | [Code](https://github.com/usail-hkust/Agent-Omit) |
| [AgentOCR: Reimagining Agent History via Optical Self-Compression](https://aclanthology.org/2026.acl-long.230/)<br>Feng et al. | ACL 2026 | Renders interaction history as an image and trains the agent to choose a compression level that saves tokens without losing task-relevant details. | [Code](https://github.com/langfengQ/AgentOCR) |
| [Experience-Evolving Multi-Turn Tool-Use Agent with Hybrid Episodic–Procedural Memory](https://proceedings.mlr.press/v306/li26bn.html)<br>Li et al. | ICML 2026 | H-EPM builds a graph of tool sequences from past successes and uses the context of earlier episodes to guide exploration on new tasks. | [Code](https://github.com/LISijia-dev/H-EPM) |
| [Learning to Remember: End-to-End Training of Memory Agents for Long-Context Reasoning](https://aclanthology.org/2026.emnlp-main.1299/)<br>Zhang et al. | EMNLP 2026 | UMA trains one policy to maintain a memory bank and answer questions, normalizing rewards separately for each kind of interaction. | [Code](https://github.com/ictnlp/unified-memory-agent) |

<!-- /papers -->

**Compare what survives a turn.** MEM1 carries forward a compact state. Memory-R1 changes entries in an external store. Context folding keeps the outcome of a subtask and removes the intermediate trace from the working context.

### Search and retrieval

<!-- papers: Search and retrieval -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Asking for Knowledge (AFK): Training RL Agents to Query External Knowledge Using Language](https://proceedings.mlr.press/v162/liu22t.html)<br>Liu et al. | ICML 2022 | Learns to ask for information while acting in a text game or grid world, using a memory of replies and a bonus for exploration. | [Code](https://github.com/IouJenLiu/AFK) |
| [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://proceedings.colm.cc/paper_files/paper/2025/hash/1377f76686d56439a2bd7a91859972f5-Abstract-Conference.html)<br>Jin et al. | COLM 2025 | Rewards the final answer after multiple searches and masks retrieved text in the loss so the model learns from its own decisions. | [Code](https://github.com/PeterGriffinJin/Search-R1) |
| [ReSearch: Learning to Reason with Search for LLMs via Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7b3a0d3a0864b66f229c0a9c84f9e950-Abstract-Conference.html)<br>Chen et al. | NeurIPS 2025 | Learns when to issue another search and how to use its results on multi-hop questions without labeled reasoning steps. | [Code](https://github.com/Agent-RL/ReCall/tree/re-search) |
| [LeTS: Learning to Think-and-Search via Process-and-Outcome Reward Hybridization](https://aclanthology.org/2025.emnlp-main.257/)<br>Zhang et al. | EMNLP 2025 | Blends a score for each reasoning and search step with the final answer reward, without requiring additional manual annotations. | [Code](https://github.com/Cheungki/LeTS) |
| [Information Gain-based Policy Optimization: A Simple and Effective Approach for Multi-Turn Search Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aadaedf7fc275bf68ad217bf1b38626e-Abstract-Conference.html)<br>Wang et al. | ICLR 2026 | IGPO rewards a search turn according to how much it increases the policy’s probability of producing the correct answer. | [Code](https://github.com/GuoqingWang1/IGPO) |
| [Thinking Forward and Backward: Multi-Objective Reinforcement Learning for Retrieval-Augmented Reasoning](https://doi.org/10.1609/aaai.v40i40.40675)<br>Wei et al. | AAAI 2026 | Bi-RAR scores each search step in two directions, checking whether it still addresses the question and moves closer to the answer. | [Author version](https://arxiv.org/abs/2511.09109) |
| [Enhancing LLM-based Search Agents via Contribution Weighted Group Relative Policy Optimization](https://aclanthology.org/2026.acl-long.1462/)<br>Wang et al. | ACL 2026 | CW-GRPO uses a judge’s assessment of retrieval utility and reasoning quality to weight each search round’s contribution to the policy update. | [Code](https://github.com/zsxmwjz/CW-GRPO) |
| [CoSearch: Joint Training of Reasoning and Document Ranking via Reinforcement Learning for Agentic Search](https://proceedings.colm.cc/paper_files/paper/2026/hash/a5c47c1b7adf19e8dc633812a4acf6d2-Abstract-Conference.html)<br>Zeng et al. | COLM 2026 | Trains the question-answering agent and document ranker together, grouping similar subqueries to compare rankings across different search paths. | [Code](https://github.com/snap-research/CoSearch) |
| [CuSearch: Curriculum Rollout Sampling via Search Depth for Agentic RAG](https://proceedings.colm.cc/paper_files/paper/2026/hash/3dd7bc009dbdb4f80566575af2ba4f4f-Abstract-Conference.html)<br>Shen et al. | COLM 2026 | Allocates more of a fixed training budget to trajectories with deeper searches, which contain more decisions about retrieval. | [Code](https://github.com/MrToser/CuSearch) |
| [ReSeek: A Self-Correcting Framework for Search Agents with Instructive Rewards](https://proceedings.mlr.press/v306/li26gq.html)<br>Li et al. | ICML 2026 | Adds an action for judging evidence and replanning a failed search, rewarding both factual accuracy and usefulness to the question. | [Code](https://github.com/TencentBAC/ReSeek) |
| [SmartSearch: Process Reward-Guided Query Refinement for Search Agents](https://doi.org/10.1145/3805712.3809700)<br>Wen et al. | SIGIR 2026 | Scores searches for novelty and usefulness, rewrites weak queries, and lets the agent continue from the revised query during training. | [Author version](https://arxiv.org/abs/2601.04888) · [Code](https://github.com/RUC-NLPIR/SmartSearch) |
| [DLLM-Searcher: Adapting Diffusion Language Model for Efficient Search Agents](https://doi.org/10.1145/3805712.3809643)<br>Zhao et al. | SIGIR 2026 | Pairs searches ending in correct and incorrect answers to train a diffusion language model, then overlaps reasoning with retrieval at inference. | [Author version](https://arxiv.org/abs/2602.07035) · [Code](https://github.com/bubble65/DLLM-Searcher) |

<!-- /papers -->

**What makes a search useful?** Search-R1 rewards the final answer. LeTS adds step scores. IGPO measures how much a search increases the probability of the correct answer. CoSearch also updates the document ranker. Check the corpus, retriever, and search budget before comparing results.

### Graph retrieval and fact-checking

<!-- papers: Graph retrieval and fact-checking -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning](https://proceedings.mlr.press/v306/luo26c.html)<br>Luo et al. | ICML 2026 | Trains an agent to query a knowledge hypergraph over multiple rounds, using retrieved facts to determine the next search. | [Code](https://github.com/LHRLAB/Graph-R1) |
| [GraphRAG-R1: Graph Retrieval-Augmented Generation with Process-Constrained Reinforcement Learning](https://doi.org/10.1145/3774904.3792589)<br>Yu et al. | WWW 2026 | Reduces the reward for successive graph queries and weighs final answer quality against the cost of retrieval and reasoning. | [Author version](https://arxiv.org/abs/2507.23581) · [Inference code](https://github.com/ycygit/GraphRAG-R1) |
| [Exploration-and-Thinking: Agentic Reasoning over Knowledge Graphs via an LLM-RL Synergized Framework](https://doi.org/10.1145/3805712.3809649)<br>Xia et al. | SIGIR 2026 | EAT uses language model judgments to shape the reward for a graph traversal policy, penalizing paths that do not logically support the answer. |  |
| [KARL: Reinforcement Learning for LLM Agents on Multi-Turn Knowledge-Intensive Agentic Tasks](https://aclanthology.org/2026.acl-long.2196/)<br>Sun et al. | ACL 2026 | Adds a curiosity reward to encourage the agent to seek missing information as it works through tasks involving structured knowledge. | [Code](https://github.com/THUDM/KARL) |
| [R³Check: Reinforcement Learning for Iterative Retrieval and Structured Reasoning in Complex Fact Checking](https://doi.org/10.1145/3805712.3809601)<br>Qi et al. | SIGIR 2026 | Trains a fact-checker to alternate evidence retrieval with reasoning using only a final claim label and checks on the response format. | [Code](https://github.com/PennyQI/R3Check) |

<!-- /papers -->

**Can a correct answer hide a bad search?** EAT checks whether the path makes sense. GraphRAG-R1 accounts for how much retrieval the answer cost. R³Check tests how far final labels and format checks alone can guide a fact-checker.

### Web and literature research

<!-- papers: Web and literature research -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [PaSa: An LLM Agent for Comprehensive Academic Paper Search](https://aclanthology.org/2025.acl-long.572/)<br>He et al. | ACL 2025 | Trains a paper-search agent on synthetic scholarly queries to decide which searches to run, which papers to read, and which references to keep. | [Code](https://github.com/bytedance/pasa) |
| [PaperSearchQA: Learning to Search and Reason over Scientific Papers with RLVR](https://aclanthology.org/2026.eacl-long.88/)<br>Burgess et al. | EACL 2026 | Trains and evaluates search policies on factual questions over a corpus of 16 million biomedical abstracts. | [Code](https://github.com/jmhb0/PaperSearchQA) |
| [DeepResearcher: Scaling Deep Research via Reinforcement Learning in Real-world Environments](https://aclanthology.org/2025.emnlp-main.22/)<br>Zheng et al. | EMNLP 2025 | Trains on live web searches, using browsing agents to extract evidence from pages that differ in format and reliability. | [Code](https://github.com/GAIR-NLP/DeepResearcher) |
| [Thinker: Training LLMs in Hierarchical Thinking for Deep Search via Multi-Turn Interaction](https://doi.org/10.1609/aaai.v40i40.40709)<br>Xu et al. | AAAI 2026 | Decomposes a question into linked subproblems, decides which need external search, and tests reinforcement learning after supervised training. | [Author version](https://arxiv.org/abs/2511.07943) · [Inference code](https://github.com/OpenSPG/KAG-Thinker) |
| [WebThinker: Empowering Large Reasoning Models with Deep Research Capability](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ae03bdef276132fae089692445725635-Abstract-Conference.html)<br>Li et al. | NeurIPS 2025 | Uses online DPO to learn from preferences over research attempts that interleave web searches, page navigation, and report drafting. | [Inference code](https://github.com/RUC-NLPIR/WebThinker) |
| [WebDancer: Towards Autonomous Information Seeking Agency](https://proceedings.neurips.cc/paper_files/paper/2025/hash/af043aee9cb137785d93195c6cf4cd96-Abstract-Conference.html)<br>Wu et al. | NeurIPS 2025 | Builds a web agent from sampled browsing demonstrations and then uses RL to improve how it gathers information on unfamiliar questions. | [Demo](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebDancer) |
| [WebSailor-V2: Bridging the Chasm to Proprietary Agents via Synthetic Data and Scalable Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9760f18785acf535321e50405fd36578-Abstract-Conference.html)<br>Li et al. | ICLR 2026 | Pairs synthetic questions built from a knowledge graph with two training environments, a simulator for iteration and the live web for final training. | [Project](https://github.com/Alibaba-NLP/DeepResearch/tree/main/WebAgent/WebSailor-V2) |
| [Unlocking Long-Horizon Agentic Search with Large-Scale End-to-End RL](https://proceedings.iclr.cc/paper_files/paper/2026/hash/af125cae03cf4c7198f93060a7edec1f-Abstract-Conference.html)<br>Gao et al. | ICLR 2026 | ASearcher trains a search policy on synthetic questions in runs that allow up to 128 actions. | [Code](https://github.com/inclusionAI/ASearcher) |
| [IterResearch: Rethinking Long-Horizon Agents with Interaction Scaling](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3369a3b268a86804237ef4702ac99ed3-Abstract-Conference.html)<br>Chen et al. | ICLR 2026 | Rebuilds the working context around a running report and discounts rewards to encourage efficient exploration over many searches. | [Reproduction](https://github.com/Chen-GX/IterResearch) |
| [Fathom-DeepResearch: Unlocking Long Horizon Information Retrieval and Synthesis for SLMs](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ca24eb48806df3af49e5ac59d8a46f67-Abstract-Conference.html)<br>Singh et al. | ICLR 2026 | Fathom-Search scores individual search and page-reading calls and reuses earlier attempts at the same prompt to train a small research agent. | [Inference code](https://github.com/FractalAIResearchLabs/Fathom-DeepResearch) |
| [Search Self-Play: Pushing the Frontier of Agent Capability without Supervision](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6ac12f42db406e6be14d669884e73212-Abstract-Conference.html)<br>Lu et al. | ICLR 2026 | Uses the same model to pose verifiable search questions and solve them, increasing difficulty as the solver improves. | [Code](https://github.com/Qwen-Applications/SSP) |
| [Fake It Till You Make It: Training Deep-Search Agents in Synthetic Search Environments](https://aclanthology.org/2026.emnlp-main.928/)<br>Xue et al. | EMNLP 2026 | SynSearch constructs tasks and a simulated search engine together so an agent can learn to query and browse a synthetic web. |  |
| [Chaining the Evidence: Robust Reinforcement Learning for Deep Search Agents with Citation-Aware Rubric Rewards](https://aclanthology.org/2026.acl-long.950/)<br>Zhang et al. | ACL 2026 | CaRR splits a question into checkable subclaims and rewards the agent for connecting them with citations that support each link. | [Code](https://github.com/THUDM/CaRR) |
| [DEEPRUBRIC: Evidence-Tree Rubric Supervision for Efficient Reinforcement Learning of Deep Research Agents](https://aclanthology.org/2026.emnlp-main.2267/)<br>Zhu et al. | EMNLP 2026 | Builds a tree of evidence before writing a research question, then uses the resulting evaluation criteria to reward the agent’s report. | [Code](https://github.com/ZMingHang/DeepRubric-Code) |

<!-- /papers -->

[Back to topics](#browse-by-topic)

## 3. Computers, code, and perception

The environment determines what feedback is available. An app can expose a screen, a database can return rows, and a code runner can report a failed test. Some of these observations also supply the training reward.

### Browsers and desktops

<!-- papers: Browsers and desktops -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [A data-driven approach for learning to control computers](https://proceedings.mlr.press/v162/humphreys22a.html)<br>Humphreys et al. | ICML 2022 | Combines RL with a policy trained on human demonstrations to learn keyboard and mouse actions for a range of browser tasks in MiniWoB++. |  |
| [WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents](https://proceedings.neurips.cc/paper_files/paper/2022/hash/82ad13ec01f9fe44c01cb91814fd7b8c-Abstract-Conference.html)<br>Yao et al. | NeurIPS 2022 | Trains shopping agents to search, inspect products, and buy an item, with a terminal reward for matching the shopper’s requirements. | [Code](https://github.com/princeton-nlp/WebShop) |
| [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c66e1fcc9691aae706250638f36f681b-Abstract-Conference.html)<br>Qi et al. | ICLR 2025 | Generates new browser tasks from failed attempts and uses an outcome reward model to train the agent on the resulting curriculum. | [Code](https://github.com/THUDM/WebRL) |
| [WebAgent-R1: Training Web Agents via End-to-End Multi-Turn Reinforcement Learning](https://aclanthology.org/2025.emnlp-main.401/)<br>Wei et al. | EMNLP 2025 | Collects browser interactions asynchronously and tests how much an agent can learn from a binary task-success signal on WebArena-Lite. | [Code](https://github.com/weizhepei/WebAgent-R1) |
| [ComputerRL: Scaling End-to-End Online Reinforcement Learning for Computer Use Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/28707388472adc117714e83d44bfaebb-Abstract-Conference.html)<br>Lai et al. | ICLR 2026 | Runs parallel virtual desktops and alternates RL with supervised updates to keep the policy exploring during long training runs. | [Evaluation code](https://github.com/THUDM/ComputerRL) |
| [SEAgent: Self-Evolving Computer Use Agent with Autonomous Learning from Experience](https://proceedings.mlr.press/v306/sun26w.html)<br>Sun et al. | ICML 2026 | Learns unfamiliar software through increasingly difficult tasks generated from exploration, using a world model to assess intermediate states. | [Code](https://github.com/SunzeY/SEAgent) |
| [HiconAgent: History Context-aware Policy Optimization for GUI Agents](https://doi.org/10.1109/cvpr54509.2026.01217)<br>Zhou et al. | CVPR 2026 | Varies the amount of screen history during training and aligns the policy’s choices with a compressed view that retains earlier actions. | [Author version](https://arxiv.org/abs/2512.01763) · [Code](https://github.com/iLearn-Lab/CVPR26-HiconAgent) |

<!-- /papers -->

### Mobile interfaces

<!-- papers: Mobile interfaces -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [DigiRL: Training In-The-Wild Device-Control Agents with Autonomous Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1704ddd0bb89f159dfe609b32c889995-Abstract-Conference.html)<br>Bai et al. | NeurIPS 2024 | Moves from offline experience to live Android interaction, using a vision-language evaluator to judge task completion. | [Code](https://github.com/DigiRL-agent/digirl) |
| [Digi-Q: Learning VLM Q-Value Functions for Training Device-Control Agents](https://proceedings.iclr.cc/paper_files/paper/2025/hash/519abe71ee55aac4fe821bbd731c6645-Abstract-Conference.html)<br>Bai et al. | ICLR 2025 | Learns action values offline from frozen visual and language features, then extracts a policy for device control. | [Code](https://github.com/DigiRL-agent/digiq) |
| [DistRL: An Asynchronous Distributed Reinforcement Learning Framework for On-Device Control Agent](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b9e472cd579c83e2f6aa3459f46aac28-Abstract-Conference.html)<br>Wang et al. | ICLR 2025 | Separates mobile data collection from centralized training so several devices can gather experience while the policy updates. | [Code](https://github.com/ai-agents-2030/DistRL-open) |
| [MobileRL: Online Agentic Reinforcement Learning for Mobile GUI Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3b6aaffec941f98930753fa6d6de7263-Abstract-Conference.html)<br>Xu et al. | ICLR 2026 | Adapts replay to task difficulty and scales each successful attempt’s reward using the shortest successful trajectory sampled for that task. | [Evaluation code](https://github.com/THUDM/MobileRL) |
| [Mobile-R1: Towards Interactive Capability for VLM-Based Mobile Agent via Systematic Training](https://aclanthology.org/2026.acl-long.1422/)<br>Gu et al. | ACL 2026 | Moves from learning the response format to practicing individual phone actions and finally completing entire tasks, including recovery from errors. | [Project](https://mobile-r1.github.io/Mobile-R1/) |
| [Experience-driven Multi-turn Reinforcement Learning for GUI Agents](https://aclanthology.org/2026.acl-long.428/)<br>Lu et al. | ACL 2026 | UI-S1’s EMPO algorithm reuses a recorded screen transition when the actions match. On a mismatch, it can substitute the expert action to keep the rollout going. | [Code](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1) |
| [Android Coach: Improve Online Agentic Training Efficiency with Single State Multiple Actions](https://aclanthology.org/2026.acl-long.613/)<br>Gan et al. | ACL 2026 | Learns a critic to compare several actions from one emulator state, reducing the number of costly device interactions needed for training. | [Code](https://github.com/gguogan/Android_Coach) |
| [InquireMobile: Teaching VLM-based Mobile Agent to Request Human Assistance via Reinforcement Fine-Tuning](https://aclanthology.org/2026.acl-long.1487/)<br>Ai et al. | ACL 2026 | Trains a mobile agent to request human confirmation at ambiguous steps and evaluates its questions separately from task completion. | [Code](https://github.com/BIT-AQH/InquireMobile) |
| [GSAR: Goal-State-Anchor Rewards for Mobile GUI Agents with Self-Evolving Data Synthesis](https://aclanthology.org/2026.emnlp-main.2095/)<br>Zhang et al. | EMNLP 2026 | Extracts relevant interface elements from successful end states and uses them as reference points to score subsequent attempts. | [Code](https://github.com/lossooo/GSAR) |

<!-- /papers -->

**How much device access does training require?** Digi-Q learns from recorded actions, DigiRL adds live Android interaction, and DistRL collects experience on several devices at once. Compare the number of live interactions alongside task success.

### Programming and software engineering

<!-- papers: Programming and software engineering -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [RLEF: Grounding Code LLMs in Execution Feedback with Reinforcement Learning](https://proceedings.mlr.press/v267/gehring25a.html)<br>Gehring et al. | ICML 2025 | Trains a code generator to inspect test results and revise a program over multiple attempts on competitive programming problems. |  |
| [Group Verification-based Policy Optimization for Interactive Coding Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4d42cada32bb5119df5e5a2f0704c014-Abstract-Conference.html)<br>Dai et al. | ICLR 2026 | GVPO combines final correctness with checks on intermediate execution failures to assign credit across a coding session. | [Code](https://github.com/Celoond/GVPO) |
| [Co-Evolving LLM Coder and Unit Tester via Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d38653cdaa8e992549e1e9e1621610d7-Abstract-Conference.html)<br>Wang et al. | NeurIPS 2025 | CURE scores programs on supplied tests and generated tests on their ability to distinguish correct programs, then evaluates test revision after failures. | [Code](https://github.com/Gen-Verse/CURE) |
| [Scaling Agentic Verifier for Competitive Coding](https://proceedings.mlr.press/v306/ma26av.html)<br>Ma et al. | ICML 2026 | Trains a verifier to run competing programs and refine test inputs until the programs’ behavior reveals a disagreement. |  |
| [Kevin: Multi-Turn RL for Generating CUDA Kernels](https://proceedings.iclr.cc/paper_files/paper/2026/hash/86ba836d4c5dd859d795a172911745e2-Abstract-Conference.html)<br>Baronio et al. | ICLR 2026 | Uses correctness and measured speedup to reward repeated revisions of CUDA kernels, comparing sequential improvement with independent attempts. |  |
| [One Tool Is Enough: Reinforcement Learning of LLM Agents for Repository-Level Code Navigation](https://proceedings.mlr.press/v306/zhang26an.html)<br>Zhang et al. | ICML 2026 | RepoNavigator learns to locate code that needs editing using one tool that jumps to a symbol’s definition. | [Figures](https://github.com/JesseZZZZZ/RepoNavigator) |
| [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://proceedings.mlr.press/v306/wei26x.html)<br>Wei et al. | ICML 2026 | Trains one model to introduce and repair bugs in sandboxed repositories, using changes to tests to specify each challenge. |  |
| [ReLook: Vision-Grounded RL with a Multimodal LLM Critic for Agentic Web Coding](https://aclanthology.org/2026.acl-long.1167/)<br>Li et al. | ACL 2026 | Uses a visual critic to guide web code revisions from rendered screenshots and assigns zero reward to pages that fail to render. |  |

<!-- /papers -->

### Interactive theorem proving

<!-- papers: Interactive theorem proving -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [TacticZero: Learning to Prove Theorems from Scratch with Deep Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2021/hash/4dea382d82666332fb564f2e711cbc71-Abstract.html)<br>Wu et al. | NeurIPS 2021 | Learns which proof branch to revisit and which tactic and arguments to try next from the subgoals returned by HOL4. | [Proof examples (ZIP)](https://proceedings.neurips.cc/paper_files/paper/2021/file/4dea382d82666332fb564f2e711cbc71-Supplemental.zip) |
| [HyperTree Proof Search for Neural Theorem Proving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/a8901c5e85fb8e1823bbf0f755053672-Abstract-Conference.html)<br>Lample et al. | NeurIPS 2022 | Uses earlier proof searches to train both a tactic generator and a critic that estimates how likely a remaining goal is to be solved. | [Code](https://github.com/facebookresearch/Evariste) |
| [DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b3b55c366d641c07180c40e4f978f311-Abstract-Conference.html)<br>Xin et al. | ICLR 2025 | Trains on a binary verdict for each complete proof, then uses intermediate Lean states to guide tree search at inference. | [Inference code](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5) |
| [Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://proceedings.iclr.cc/paper_files/paper/2026/hash/13e8be77982beb73d7ed0bbf122f9f3c-Abstract-Conference.html)<br>Lin et al. | ICLR 2026 | Splits RL inputs evenly between new proofs and repairs of earlier attempts with Lean errors. At inference, the model can revise a proof repeatedly. | [Inference code](https://github.com/Goedel-LM/Goedel-Prover-V2) |
| [BFS-Prover-V2: Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers](https://proceedings.mlr.press/v306/xin26d.html)<br>Xin et al. | ICML 2026 | Filters individual tactics from previous searches for multi-turn off-policy training and adds a separate planner to guide search at inference. | [Inference code](https://github.com/ByteDance-Seed/BFS-Prover-V2) |
| [Learning to Explore the Crux in Formal Theorem Proving](https://aclanthology.org/2026.emnlp-main.1932/)<br>Li et al. | EMNLP 2026 | EBFS explores uncertain proof steps, rewards steps on a successful path, penalizes the first Lean error, and leaves ambiguous steps unscored. |  |

<!-- /papers -->

**When does the prover see its mistakes?** A tactic can close a goal, produce new subgoals, or return an error. DeepSeek-Prover-V1.5 uses those states during search. Goedel-Prover-V2 also trains on repairs. [Li et al.’s survey](https://proceedings.colm.cc/paper_files/paper/2024/hash/1e680f115a22d60cbc228a0c6dae5936-Abstract-Conference.html) explains how individual tactics form a proof.

### Data analysis and databases

<!-- papers: Data analysis and databases -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ML-Agent: Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://proceedings.mlr.press/v306/liu26i.html)<br>Liu et al. | ICML 2026 | Converts feedback from machine learning experiments into step rewards so an agent can improve after individual actions. | [SFT code](https://github.com/MASWorks/ML-Agent) |
| [TaREx: Reinforcement Learning for Code-Driven Table Reasoning](https://doi.org/10.1609/aaai.v40i37.40415)<br>Lei et al. | AAAI 2026 | Learns when to reason in text and when to run Python on a table, using the returned value or updated DataFrame to choose the next operation. |  |
| [SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL](https://aclanthology.org/2026.acl-long.1677/)<br>Hua et al. | ACL 2026 | Lets an agent execute and revise SQL queries, adjusting the turn budget to question difficulty and rewarding efficient exploration. |  |
| [TRUST-SQL: Tool-Integrated Multi-Turn Reinforcement Learning for Text-to-SQL over Unknown Schemas](https://aclanthology.org/2026.emnlp-main.2560/)<br>Jian et al. | EMNLP 2026 | Trains an agent to discover an unknown database schema with tools and separates credit for exploration from credit for executing the final query. | [Artifacts](https://huggingface.co/collections/AIJian/trustsql) |

<!-- /papers -->

### Visual actions and embodied control

<!-- papers: Visual actions and embodied control -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Large Language Models as Generalizable Policies for Embodied Tasks](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8f9461d11e8ce9b0b28b21bfc645d74e-Abstract-Conference.html)<br>Szot et al. | ICLR 2024 | LLaRP trains adapters around a frozen language model to turn visual observations and instructions into actions for rearranging objects. | [Code](https://github.com/apple-aiml-research/ml-llarp) |
| [From Multimodal LLMs to Generalist Embodied Agents: Methods and Lessons](https://doi.org/10.1109/cvpr52734.2025.00995)<br>Szot et al. | CVPR 2025 | Shares an action vocabulary across simulated tasks and tests how online RL and cross-domain experience affect transfer to unfamiliar environments. | [Author version](https://arxiv.org/abs/2412.08442) |
| [VAGEN: Reinforcing World Model Reasoning for Multi-Turn VLM Agents](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fc6688d75adde86b9df910769c1d02e3-Abstract-Conference.html)<br>Wang et al. | NeurIPS 2025 | Rewards agents for estimating the current visual state and predicting the next one, then compares representations across tasks. | [Code](https://github.com/mll-lab-nu/VAGEN/tree/vagen-legacy) |
| [GTR: Guided Thought Reinforcement Prevents Thought Collapse in RL-Based VLM Agent Training](https://doi.org/10.1109/iccv51701.2025.01752)<br>Wei et al. | ICCV 2025 | Studies why outcome-only training can reduce reasoning diversity and tests an automatic step corrector in card games and ALFWorld. | [Author version](https://arxiv.org/abs/2503.08525) · [Code](https://github.com/weit123/GTR) |
| [Training One Model to Master Cross-Level Agentic Actions via Reinforcement Learning](https://doi.org/10.1109/cvpr54509.2026.00075)<br>He et al. | CVPR 2026 | Trains one Minecraft policy to switch between high-level commands and precise low-level actions as the situation changes. | [Author version](https://arxiv.org/abs/2512.09706) · [Code](https://github.com/CraftJarvis/OpenHA) |
| [Active Exploring like a Pigeon: Reinforcing Spatial Reasoning via Agentic Vision-Language Models](https://proceedings.mlr.press/v306/deng26x.html)<br>Deng et al. | ICML 2026 | Tracks objects in a changing spatial map and checks intermediate spatial claims with Python to supply more frequent rewards. | [Code](https://github.com/dw-dengwei/active-spatial-reasoning) |

<!-- /papers -->

### Image tools and multimodal search

<!-- papers: Image tools and multimodal search -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [VTool-R1: VLMs Learn to Think with Images via Reinforcement Learning on Multimodal Tool Use](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7e6f445a74cdb71931aac64f1e3f49c9-Abstract-Conference.html)<br>Wu et al. | ICLR 2026 | Trains a vision-language model to call Python image-editing tools and use the resulting intermediate images in later reasoning. | [Code](https://github.com/VTool-R1/training-v2) |
| [AdaReasoner: Dynamic Tool Orchestration for Iterative Visual Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e6f8759254d86ea9c197d30b92b313ca-Abstract-Conference.html)<br>Song et al. | ICLR 2026 | Optimizes full sequences of visual tool calls so the agent can change tools in response to intermediate results. | [Code](https://github.com/ssmisya/AdaReasoner) |
| [SpaceTools: Tool-Augmented Spatial Reasoning via Double Interactive RL](https://doi.org/10.1109/cvpr54509.2026.03461)<br>Chen et al. | CVPR 2026 | Combines single-tool and multi-tool demonstrations before training a model to coordinate depth, segmentation, and pose tools through interaction. | [Author version](https://arxiv.org/abs/2512.04069) · [Code](https://github.com/spacetools/SpaceTools) |
| [CodeDance: A Dynamic Tool-integrated MLLM for Executable Visual Reasoning](https://doi.org/10.1109/cvpr54509.2026.01790)<br>Song et al. | CVPR 2026 | Rewards a model for composing executable visual programs that draw or measure evidence while controlling unnecessary tool use. | [Author version](https://arxiv.org/abs/2512.17312) · [Code](https://github.com/CodeDance-VL/CodeDance) |
| [Agent0-VL: Exploring Self-Evolving Agent for Tool-Integrated Vision-Language Reasoning](https://proceedings.mlr.press/v306/liu26fa.html)<br>Liu et al. | ICML 2026 | Uses one policy both to solve visual tasks with tools and to check and repair solutions, updating it with trajectories from both roles. | [Code](https://github.com/aiming-lab/Agent0/tree/main/Agent0-VL) |
| [RSAgent: Learning to Reason and Act via Multi-Turn Tool Invocations for Text-Guided Segmentation](https://proceedings.mlr.press/v306/he26av.html)<br>He et al. | ICML 2026 | Trains an agent to query visual tools repeatedly, using previous observations to relocate objects and refine segmentation masks. |  |
| [VRAG-RL: Empower Vision-Perception-Based RAG for Visually Rich Information Understanding via Iterative Reasoning with Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/529b876b5d87f997e98ed925a3ce9f01-Abstract-Conference.html)<br>Wang et al. | NeurIPS 2025 | Trains a retrieval agent to crop and rescale visually rich documents so it can inspect evidence at several resolutions. | [Code](https://github.com/Alibaba-NLP/VRAG) |
| [MMSearch-R1: Incentivizing LMMs to Search](https://aclanthology.org/2026.acl-long.114/)<br>Wu et al. | ACL 2026 | Combines answer reward with a search penalty so a multimodal model learns when to ask an image or text search engine for help. | [Code](https://github.com/EvolvingLMMs-Lab/multimodal-search-r1) |
| [Patho-AgenticRAG: Towards Multimodal Agentic Retrieval-Augmented Generation for Pathology VLMs via Reinforcement Learning](https://doi.org/10.1609/aaai.v40i35.40239)<br>Zhang et al. | AAAI 2026 | Trains a router to choose when and how to search pathology textbooks. A separate retrieval agent refines the search using the returned pages. | [Author version](https://arxiv.org/abs/2508.02258) · [Retrieval code](https://github.com/Wenchuan-Zhang/Patho-AgenticRAG) |
| [MM-DeepResearch: A Simple and Effective Multimodal Agentic Search Baseline](https://proceedings.mlr.press/v306/yao26q.html)<br>Yao et al. | ICML 2026 | Combines traces from specialized search agents and trains on an offline engine that supports multiple kinds of multimodal queries. | [Code](https://github.com/HJYao00/MM-DeepResearch) |

<!-- /papers -->

### Video and audio

<!-- papers: Video and audio -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [FrameThinker: Learning to Think with Long Videos via Multi-Turn Frame Spotlighting](https://proceedings.iclr.cc/paper_files/paper/2026/hash/79ba1b827d3fc58e129d1cbfc8ff69f2-Abstract-Conference.html)<br>He et al. | ICLR 2026 | Teaches frame-selection actions with demonstrations and then uses rewards to learn which moments of a long video merit closer inspection. | [Code](https://github.com/lcqysl/FrameThinker) |
| [PyVision-RL: Forging Open Agentic Vision Models via RL](https://proceedings.mlr.press/v306/zhao26ab.html)<br>Zhao et al. | ICML 2026 | Rewards repeated use of visual tools and lets a video agent construct its context by requesting relevant frames as needed. | [Code](https://github.com/agents-x-project/PyVision-RL) |
| [VideoSearcher: Empowering Video Deep Research with Multi-Tool Agentic Reasoning via Reinforcement Learning](https://aclanthology.org/2026.emnlp-main.1373/)<br>Gao et al. | EMNLP 2026 | Trains the agent’s tool choices and answer accuracy with separate learning signals for questions that require investigating a video. | [Code](https://github.com/Stephen-gzk/VideoSearcher) |
| [OmniReasoner: Thinking with Long Audio-Video via Native Tool Use](https://aclanthology.org/2026.emnlp-main.2157/)<br>Chen et al. | EMNLP 2026 | Learns whether and where to zoom from a sparse audiovisual preview into a denser clip before answering. | [Code](https://github.com/RockyChen0205/OmniReasoner) |
| [AuTAgent: A Reinforcement Learning Framework for Tool-Augmented Audio Reasoning](https://proceedings.mlr.press/v306/tong26l.html)<br>Tong et al. | ICML 2026 | Rewards a tool selector when a frozen audio model answers more accurately with the chosen tools than without them. | [Project](https://tongsiqian.github.io/AuTAgent) |

<!-- /papers -->

[Back to topics](#browse-by-topic)

## 4. Learning with people and other agents

A partner’s reply changes what an agent can observe. Check who supplies that reply, who receives the reward, and whether the partner’s policy also changes during training. For a starting point, see the [multi-agent RL reading path](#multi-agent-rl-reading-path).

### Dialogue and user assistance

<!-- papers: Dialogue and user assistance -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [GPT-Critic: Offline Reinforcement Learning for End-to-End Task-Oriented Dialogue Systems](https://openreview.net/forum?id=qaxhBG1UUaS)<br>Jang et al. | [ICLR 2022](https://iclr.cc/virtual/2022/poster/6823) | Trains a critic on logged dialogues and uses it to select which replies generated by GPT-2 the dialogue policy should imitate. | [Code](https://github.com/jys5609/GPT-Critic) |
| [Offline Reinforcement Learning for Mixture-of-Expert Dialogue Management](https://proceedings.neurips.cc/paper_files/paper/2023/hash/12bcf58a1c09a0fcb5310f3589291ab4-Abstract-Conference.html)<br>Gupta et al. | NeurIPS 2023 | Learns a dialogue policy offline by choosing among language model experts that express different conversational intentions. |  |
| [Plug-and-Play Policy Planner for Large Language Model Powered Dialogue Agents](https://proceedings.iclr.cc/paper_files/paper/2024/hash/29e8437db7b549160ce03d336ff66f65-Abstract-Conference.html)<br>Deng et al. | ICLR 2024 | PPDPP trains a planner through simulated conversations to select a dialogue strategy that steers a language model toward the user’s goal. | [Code](https://github.com/dengyang17/PPDPP) |
| [Multi-turn Reinforcement Learning with Preference Human Feedback](https://proceedings.neurips.cc/paper_files/paper/2024/hash/d77a7b289361abff82bdd2fb537ae152-Abstract-Conference.html)<br>Shani et al. | NeurIPS 2024 | Learns from comparisons between complete conversations and tests whether a teacher can guide a student over several turns. | [Data (archived)](https://github.com/google-research-datasets/Education-Dialogue-Dataset) |
| [Regressing the Relative Future: Efficient Policy Optimization for Multi-turn RLHF](https://proceedings.iclr.cc/paper_files/paper/2025/hash/186094ef879dcbd5ef6879782916c309-Abstract-Conference.html)<br>Gao et al. | ICLR 2025 | REFUEL estimates the future value of a reply from conversations generated by the current policy, accounting for how early replies change later turns. | [Code](https://github.com/ZhaolinGao/REFUEL) |
| [CollabLLM: From Passive Responders to Active Collaborators](https://proceedings.mlr.press/v267/wu25i.html)<br>Wu et al. | ICML 2025 | Simulates how users might respond to a candidate reply and rewards choices that improve the collaboration over later turns. | [Code](https://github.com/microsoft/CollabLLM) |
| [Reinforcing Real-world Service Agents: Balancing Utility and Cost in Task-oriented Dialogue](https://proceedings.mlr.press/v306/gao26aj.html)<br>Gao et al. | ICML 2026 | InteractCS-RL trains a service agent with simulated customers and adjusts the reward to balance user satisfaction with interaction costs. | [Code](https://github.com/NingGao-Ai/InteractCS-RL) |
| [UCO: A Multi-Turn Interactive Reinforcement Learning Method for Adaptive Teaching with Large Language Models](https://aclanthology.org/2026.emnlp-main.222/)<br>Wei et al. | EMNLP 2026 | Rewards a tutoring agent for evidence of student progress and for giving help suited to the student’s current level of understanding. | [Code](https://github.com/ECNU-RAIL/UCO-EMNLP2026) |

<!-- /papers -->

### Clarification and expert help

<!-- papers: Clarification and expert help -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [AGILE: A Novel Reinforcement Learning Framework of LLM Agents](https://proceedings.neurips.cc/paper_files/paper/2024/hash/097c514162ea7126d40671d23e12f51b-Abstract-Conference.html)<br>Feng et al. | NeurIPS 2024 | Trains a question-answering agent to choose among consulting an expert, using tools, accessing memory, and answering the user. | [Code](https://github.com/bytarnish/AGILE) |
| [InfoPO: Information-Driven Policy Optimization for User-Centric Agents](https://proceedings.mlr.press/v306/kong26g.html)<br>Kong et al. | ICML 2026 | Credits a turn by measuring how the next action distribution changes when the user’s feedback is visible versus when it is hidden. | [Code](https://github.com/kfq20/InfoPO) |
| [Clarify or Answer: Reinforcement Learning for Agentic VQA with Context Under-specification](https://proceedings.colm.cc/paper_files/paper/2026/hash/a7e1d8520b66bc42b387626fb812f11e-Abstract-Conference.html)<br>Cao et al. | COLM 2026 | Uses supervised labels to decide when to ask for context and GRPO-CR to learn which clarifying question to ask about an image. | [Code](https://github.com/zwverse/clarify-or-answer) |
| [Ask, Answer, or Act: Learning Interaction Modes for Tool-Use Agents](https://aclanthology.org/2026.emnlp-main.1335/)<br>Fu et al. | EMNLP 2026 | Learns when to ask, answer, or call a tool from individual decisions carried out by a frozen executor, then tests the planner in multi-turn tasks. |  |
| [Pushing Forward Pareto Frontiers of Proactive Agents with Behavioral Agentic Optimization](https://proceedings.mlr.press/v306/yao26a.html)<br>Yao et al. | ICML 2026 | BAO penalizes back-to-back requests for user feedback to encourage the agent to seek information from the environment between questions. | [Code](https://github.com/yihangyao/BAO) |
| [Adaptive Collaboration with Humans: Metacognitive Policy Optimization for Multi-Agent LLMs with Continual Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/688964ef60e83fb3c3efebdffe2f06f7-Abstract-Conference.html)<br>Yang et al. | ICLR 2026 | HILA learns when to defer to an expert under a cost limit, using model proxies during training and testing human assistance separately. | [Code](https://github.com/USC-Melady/HILA) |
| [Doctor-R1: Mastering Clinical Inquiry with Experiential Agentic Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f9c2ab8d429044e0c35bcece2ff6d123-Abstract-Conference.html)<br>Lai et al. | ICLR 2026 | Separates rewards for choosing useful follow-up questions and for reaching a clinical decision in simulated consultations. | [Code](https://github.com/thu-unicorn/Doctor-R1) |
| [Language Agents for Hypothesis-driven Clinical Decision Making with Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fcedb4cd8eea1ac0f139228376e4348d-Abstract-Conference.html)<br>Bani-Harouni et al. | ICLR 2026 | LA-CDM trains an agent in simulated consultations to generate hypotheses, estimate uncertainty, and decide which test to request next. | [Code](https://github.com/dharouni/LA-CDM) |

<!-- /papers -->

**When is another question worth asking?** Compare the information gained from a user’s reply in InfoPO with the cost of asking for help in BAO. In simulated medical consultations, also check whether the reward distinguishes a useful question from a correct final decision.

### Cooperative agents

<!-- papers: Cooperative agents -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [MAPoRL2: Multi-Agent Post-Co-Training for Collaborative Large Language Models with Reinforcement Learning](https://aclanthology.org/2025.acl-long.1459/)<br>Park et al. | ACL 2025 | MAPoRL uses verifier scores across turns to train discussion participants, rewarding them for correcting mistakes and persuading teammates. | [Code](https://github.com/chanwoo-park-official/MAPoRL) |
| [Learning “Partner-Aware” Collaborators in Multi-Party Collaboration](https://proceedings.neurips.cc/paper_files/paper/2025/hash/be3e865f449b78ad35d711ac8e418c6d-Abstract-Conference.html)<br>Nath and Krishnaswamy | NeurIPS 2025 | ICR trains a collaborator to respond to a partner’s intervention. It compares how likely the same reply would be if the agent were told the intervention was unhelpful. | [Code](https://github.com/csu-signal/ICR) |
| [LLM Collaboration with Multi-Agent Reinforcement Learning](https://doi.org/10.1609/aaai.v40i38.40487)<br>Liu et al. | AAAI 2026 | MAGRPO uses a shared reward for writing and coding tasks to train several language models to coordinate across turns. | [Author version](https://arxiv.org/abs/2508.04652) · [Code](https://github.com/OpenMLRL/CoMLRL/blob/main/comlrl/trainers/reinforce/magrpo.py) |
| [AgentPO: Enhancing Multi-Agent Collaboration via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e79a54e19892f7a0b21aa5af3f52b882-Abstract-Conference.html)<br>Sun et al. | ICLR 2026 | A collaborator learns to give hints or critiques based on whether the actor solves a math problem. The actor stays frozen during training. | [Code](https://github.com/sunlin-ai/agentpo) |
| [CoMAS: Co-Evolving Multi-Agent Systems via Interaction Rewards](https://proceedings.iclr.cc/paper_files/paper/2026/hash/372593bd318ad8b34b3a8da77e20272b-Abstract-Conference.html)<br>Xue et al. | ICLR 2026 | Uses a language model to judge interactions during discussion and turns those judgments into rewards for updating each participant. | [Code](https://github.com/xxyQwQ/CoMAS) |
| [MARTI: A Framework for Multi-Agent LLM Systems Reinforced Training and Inference](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e045c55a71fb4fc04d9a20579415247d-Abstract-Conference.html)<br>Zhang et al. | ICLR 2026 | Supports asynchronous multi-turn conversations and distributed training of LLM teams. Tests collaboration on math with a fixed inference budget. | [Code](https://github.com/TsinghuaC3I/MARTI) |

<!-- /papers -->

For a broader view of team design and coordination, see [Awesome Multiagent Systems](https://github.com/JovenQvQ/Awesome-Multiagent-Systems).

### Team training and credit assignment

<!-- papers: Team training and credit assignment -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ReMA: Learning to Meta-Think for LLMs with Multi-agent Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b83514e453ff03741a5fb3e5e49f709b-Abstract-Conference.html)<br>Wan et al. | NeurIPS 2025 | Trains a planner to propose a reasoning strategy and a second agent to carry it out. Multi-turn experiments let the two exchange feedback. |  |
| [Advancing Language Multi-Agent Learning with Credit Re-Assignment for Interactive Environment Generalization](https://proceedings.colm.cc/paper_files/paper/2025/hash/80e354fdac2c7fbf439a51f4853edbac-Abstract-Conference.html)<br>He et al. | COLM 2025 | CollabUIAgents uses LLM judgments to assign credit to individual web actions and builds preference pairs for agents without fixed roles. | [Code](https://github.com/THUNLP-MT/CollabUIAgents) |
| [Stronger-MAS: Multi-Agent Reinforcement Learning for Collaborative LLMs](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f3da4165893c2465fd7e8df453c41ffa-Abstract-Conference.html)<br>Zhao et al. | ICLR 2026 | Groups decisions by both role and turn when comparing rewards, accounting for the different information each team member receives. | [Code](https://github.com/pettingllms-ai/PettingLLMs) |
| [Unlocking the Power of Multi-Agent LLM for Reasoning: From Lazy Agents to Deliberation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/62d9ece9e48573b663bc048176cfbff3-Abstract-Conference.html)<br>Zhang et al. | ICLR 2026 | Measures how much each agent influences later reasoning to discourage one partner from doing all the work. A restart action lets the reasoning agent discard misleading history. |  |
| [Learning Decentralized LLM Collaboration with Multi-Agent Actor Critic](https://proceedings.mlr.press/v306/liu26k.html)<br>Liu et al. | ICML 2026 | Compares shared and local critics with Monte Carlo updates, finding that a shared critic helps most on long tasks with sparse rewards. | [Code](https://github.com/OpenMLRL/CoMLRL/blob/main/comlrl/trainers/actor_critic/maac.py) |
| [TeamTR: Trust-Region Fine-Tuning for Multi-Agent LLM Coordination](https://proceedings.mlr.press/v306/xie26o.html)<br>Xie et al. | ICML 2026 | Evaluates each policy update with a team that already includes earlier updates. A separate trust region limits how far each language model can change. | [Code](https://github.com/Yydc/TeamTR) |
| [LangMARL: Natural Language Multi-Agent Reinforcement Learning via Semantic Credit Assignment](https://aclanthology.org/2026.emnlp-main.1837/)<br>Yao et al. | EMNLP 2026 | A central critic assigns feedback in words to individual agents. The agents revise their written policies using that feedback and replayed interactions. | [Code](https://github.com/DaRL-GenAI/LangMARL) |

<!-- /papers -->

**Where does control sit?** In [Puppeteer](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f1320d2e2842169c6fc89dcbd80e94d0-Abstract-Conference.html), the controller learns who acts next. In Agent Q-Mix, each member learns a communication policy. In [Multi²](https://proceedings.mlr.press/v306/park26h.html), the planner learns from demonstrations and RL updates the executor.

### Routing and communication

<!-- papers: Routing and communication -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Multi-Agent Collaboration via Evolving Orchestration](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f1320d2e2842169c6fc89dcbd80e94d0-Abstract-Conference.html)<br>Dang et al. | NeurIPS 2025 | Puppeteer trains a central controller to choose which agent should act next as the task evolves. | [Code](https://github.com/OpenBMB/ChatDev/tree/puppeteer) |
| [HieraMAS: Optimizing Intra-Node LLM Mixtures and Inter-Node Topology for Multi-Agent Systems](https://proceedings.mlr.press/v306/yao26h.html)<br>Yao et al. | ICML 2026 | Uses local and team rewards to choose a mix of language models for each role. A graph classifier then selects how the roles communicate. | [Code](https://github.com/tianyao-aka/HieraMAS) |
| [AMAT: Automated Multi-Agent Topology Design via Reinforcement Learning](https://proceedings.colm.cc/paper_files/paper/2026/hash/0fb98d483fa580e0354bcdd3a003a3f3-Abstract-Conference.html)<br>Zheng et al. | COLM 2026 | Uses tree search to train a policy and value network that build a team workflow one graph operation at a time. |  |
| [Agent Q-Mix: Selecting the Right Action for LLM Multi-Agent Systems through Reinforcement Learning](https://proceedings.colm.cc/paper_files/paper/2026/hash/6b7eb3627ebe478f4d5233aaff46d480-Abstract-Conference.html)<br>Jiang et al. | COLM 2026 | Uses QMIX to train agents to choose communication actions each round. Their choices form a graph, and the reward balances accuracy against token cost. | [Code](https://github.com/ericjiang18/Agent-Q-Mix) |
| [Dynamic Context Allocation for Concurrent Multi-Agent LLMs](https://aclanthology.org/2026.emnlp-main.1785/)<br>Na et al. | EMNLP 2026 | Trains a central allocator to edit a shared record and decide which entries each worker can see before each round. Worker roles stay fixed. |  |

<!-- /papers -->

### Debate and verification

<!-- papers: Debate and verification -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ACC-Collab: An Actor-Critic Approach to Multi-Agent LLM Collaboration](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e187897ed7780a579a0d76fd4a35d107-Abstract-Conference.html)<br>Estornell et al. | ICLR 2025 | Uses preference optimization to train one model to propose and revise answers and a second to critique them. | [Code](https://github.com/LlenRotse/ACC-Collab) |
| [Advancing Collaborative Debates with Role Differentiation through Multi-Agent Reinforcement Learning](https://aclanthology.org/2025.acl-long.1105/)<br>Li et al. | ACL 2025 | MLC learns roles as the debate unfolds. It rewards agreement with the target answer while encouraging speakers to develop complementary behaviors. |  |
| [MALT: Improving Reasoning with Multi-Agent LLM Training](https://proceedings.colm.cc/paper_files/paper/2025/hash/70270a1bc28ecb2a2aefad566c5e556b-Abstract-Conference.html)<br>Motwani et al. | COLM 2025 | Propagates final answer scores back through a tree of attempts to construct training examples for the generator, verifier, and refiner. | [Project](https://multiagentllmtraining.com/) |
| [Learning to Deliberate: Meta-policy Collaboration for Agentic LLMs with Multi-agent Reinforcement Learning](https://doi.org/10.1609/aaai.v40i35.40228)<br>Yang and Thomason | AAAI 2026 | Uses SoftRankPO to teach agents when to defend, revise, or concede an answer after seeing what their peers proposed. | [Author version](https://arxiv.org/abs/2509.03817) |
| [Epistemic Gain, Aleatoric Cost: Uncertainty Decomposition in Multi-Agent Debate for Math Reasoning](https://proceedings.mlr.press/v306/qiao26a.html)<br>Qiao et al. | ICML 2026 | UMAD rewards informative influence on peers and downweights unstable answers from individual agents during math debates. | [Code](https://github.com/qiaodan-cuhk/UMAD) |
| [Debate-aware Learning Makes LLMs Genuine Debaters](https://aclanthology.org/2026.emnlp-main.1907/)<br>Zhang et al. | EMNLP 2026 | Combines imitation with RL and measures whether agents address rebuttals and revise their beliefs when an opponent makes a strong argument. | [Code](https://github.com/celtics07836/Debate-Aware-Learning) |
| [Multi-Agent Evolve: LLM Self-Improve through Co-evolution](https://aclanthology.org/2026.emnlp-main.1734/)<br>Chen et al. | EMNLP 2026 | Multi-Agent Evolve trains one model in three roles. A proposer sets challenges, a solver answers, and a judge supplies feedback. | [Code](https://github.com/ulab-uiuc/Multi-agent-evolve) |

<!-- /papers -->

### Teams using tools

<!-- papers: Teams using tools -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/af88968c84990a352cedf922b635b140-Abstract-Conference.html)<br>Chen et al. | NeurIPS 2025 | MMOA-RAG keeps the retriever fixed and trains the query rewriter, document selector, and answer generator with a shared score and role-specific penalties. | [Code](https://github.com/chenyiqun/MMOA-RAG) |
| [End-to-End Optimization of LLM-Driven Multi-Agent Search Systems via Heterogeneous-Group-Based Reinforcement Learning](https://aclanthology.org/2026.acl-long.1399/)<br>Chen et al. | ACL 2026 | MHGPO trains one language model in three roles. It compares search attempts and passes the final reward back to the query rewriter, snippet reranker, and answer writer. |  |
| [DECOR: Learning to Decompose and Collaborate in Deep Search via Multi-Agent Reinforcement Learning](https://proceedings.mlr.press/v306/chen26gp.html)<br>Chen et al. | ICML 2026 | Trains a search planner, a memory filter, and an answer writer using feedback on each role alongside the quality of the team’s answer. |  |
| [Assembling the CREW: A Collaborative Multi-agent Reinforcement Learning Framework for Automated Related Work Generation](https://aclanthology.org/2026.emnlp-main.2052/)<br>Dang et al. | EMNLP 2026 | CREW uses independent PPO with a shared policy. Agents decide when to retrieve papers, share evidence, write, or critique a draft and earn rewards for improvements. | [Code](https://github.com/YenPBao/CREW-Collaborative-MARL) |
| [MARS2: Scaling Multi-Agent Tree Search via Reinforcement Learning for Code Generation](https://aclanthology.org/2026.acl-long.1538/)<br>Li et al. | ACL 2026 | Code generation agents explore a shared search tree. Each agent learns from the rewards along paths it helped construct. | [Code](https://github.com/TsinghuaC3I/MARTI/tree/main/examples/mars2) |
| [Mixture-of-Minds: Multi-Agent Reinforcement Learning for Table Understanding](https://aclanthology.org/2026.acl-long.112/)<br>Zhou et al. | ACL 2026 | Trains a planner, coder, and answerer with rewards for the plan, execution, and answer on table questions. Tree search supplies example trajectories. | [Code](https://github.com/Tonyzhou98/mixture-of-minds) |
| [MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](https://proceedings.mlr.press/v306/yang26dh.html)<br>Yang et al. | ICML 2026 | The query generator learns from executing SQL against a live database. Separate agents identify relevant schema elements and select a solution. | [Code](https://github.com/YangHaolin0526/MARS-SQL) |
| [Multi²: Hierarchical Multi-Agent Decision-Making with LLM-Based Agents in Interactive Environments](https://proceedings.mlr.press/v306/park26h.html)<br>Park and Kwon | ICML 2026 | A supervised planner proposes subgoals. The executor learns individual actions first from offline data and then by interacting with the environment. | [Code](https://github.com/park-sangeun/Multi-Square) |

<!-- /papers -->

[Back to the multi-agent reading path](#multi-agent-rl-reading-path)

### Negotiation and social reasoning

<!-- papers: Negotiation and social reasoning -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Deal or No Deal? End-to-End Learning of Negotiation Dialogues](https://aclanthology.org/D17-1259/)<br>Lewis et al. | EMNLP 2017 | One negotiator learns from the value of its final deal against a fixed partner. The authors interleave supervised updates to keep the dialogue intelligible. | [Code (archived)](https://github.com/facebookresearch/end-to-end-negotiator) |
| [How to Motivate Your Dragon: Teaching Goal-Driven Agents to Speak and Act in Fantasy Worlds](https://aclanthology.org/2021.naacl-main.64/)<br>Ammanabrolu et al. | NAACL 2021 | Trains a character to choose between speaking to another character and acting in the game world while pursuing a quest. |  |
| [EPO: Explicit Policy Optimization for Strategic Reasoning in LLMs via Reinforcement Learning](https://aclanthology.org/2025.acl-long.747/)<br>Liu et al. | ACL 2025 | Explicit Policy Optimization (EPO) trains a strategy model to advise a frozen language agent during an interaction. The authors test the advice in SOTOPIA. | [Code](https://github.com/lxqpku/EPO) |
| [Towards Strategic Persuasion with Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5f7a70bed3eb5ca4e3f6944af73f2819-Abstract-Conference.html)<br>Cheng and You | ICLR 2026 | Trains a sender on the payoff gained by influencing a receiver’s decision. Experiments compare one round of persuasion with three. |  |
| [Language Agents with Reinforcement Learning for Strategic Play in the Werewolf Game](https://proceedings.mlr.press/v235/xu24ad.html)<br>Xu et al. | ICML 2024 | Uses a language model to propose possible statements and moves in Werewolf and an RL policy to select among them. |  |
| [Learning to Discuss Strategically: A Case Study on One Night Ultimate Werewolf](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8cea78701eb986f3ec357eb9b7c6badd-Abstract-Conference.html)<br>Jin et al. | NeurIPS 2024 | Learns a discussion policy for One Night Ultimate Werewolf and uses it to guide what the language agent says as players’ beliefs change. | [Code](https://github.com/KylJin/Werewolf) |
| [Training Language Models for Social Deduction with Multi-Agent Reinforcement Learning](https://doi.org/10.65109/phjj9903)<br>Sarkar et al. | AAMAS 2025 | Trains listeners to infer the hidden role in a social deduction game and rewards speakers for how their messages change other players’ beliefs. | [Author version](https://arxiv.org/abs/2502.06060) · [Code](https://github.com/SocialDeductionLLM/SocialDeductionLLM) |
| [Multi-agent KTO: Enhancing Strategic Interactions of Large Language Model in Language Game](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9d276b0a087efdd2404f3295b26c24c1-Abstract-Conference.html)<br>Ye et al. | NeurIPS 2025 | MaKTO learns from desirable and undesirable decisions in Werewolf. It compares ways to label individual moves using evidence beyond who won the game. | [Game and data code](https://github.com/ReneeYe/MaKTO-Werewolf) |
| [The Stackelberg Speaker: Optimizing Persuasive Communication in Social Deduction Games](https://aclanthology.org/2026.acl-long.250/)<br>Zhang et al. | ACL 2026 | The Stackelberg Speaker uses GRPO to reward messages that make a desired reply from the next player more likely in social deduction games. | [Code](https://github.com/CjangCjengh/leader_follower) |

<!-- /papers -->

**What counts as a good move?** In Deal or No Deal, a negotiator receives the value of the agreement. In MaKTO, players learn from judgments about individual moves. The Stackelberg Speaker asks how one utterance changes the next player’s likely response.

### Strategic interaction and self-play

<!-- papers: Strategic interaction and self-play -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [A Unified Game-Theoretic Approach to Multiagent Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2017/hash/3323fe11e9595c09af38fe67567a9394-Abstract.html)<br>Lanctot et al. | NeurIPS 2017 | PSRO trains a best response to a mixture of past policies, adds it to the population, and uses game outcomes to update the mixture. | [OpenSpiel implementation](https://github.com/google-deepmind/open_spiel/tree/master/open_spiel/python/algorithms/psro_v2) |
| [Learning with Opponent-Learning Awareness](https://doi.org/10.65109/hgwa8807)<br>Foerster et al. | AAMAS 2018 | LOLA anticipates how a policy change will affect an opponent’s next learning step and uses that response to guide its own update. | [Author version](https://www.cs.ox.ac.uk/people/shimon.whiteson/pubs/foersteraamas18.pdf) · [Code](https://github.com/alshedivat/lola) |
| [Emergent Tool Use From Multi-Agent Autocurricula](https://openreview.net/forum?id=SkxpxJBKwS)<br>Baker et al. | [ICLR 2020](https://iclr.cc/virtual_2020/poster_SkxpxJBKwS.html) | In hide-and-seek, one team learns to build shelters with boxes. Its opponents learn to use ramps to get inside, creating new challenges for both sides. | [Environment (archived)](https://github.com/openai/multi-agent-emergence-environments) |
| [SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3ba7c8c36b71b2fc31fae3361aefefbf-Abstract-Conference.html)<br>Liu et al. | ICLR 2026 | Trains against improving opponents in zero-sum games and estimates advantages separately for players in different roles. | [Code](https://github.com/spiral-rl/spiral) |
| [MARSHAL: Incentivizing Multi-Agent Reasoning via Self-Play with Strategic LLMs](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0b1b52b624ce69e0241eac91f8df0bce-Abstract-Conference.html)<br>Yuan et al. | ICLR 2026 | Assigns credit by turn and normalizes it separately for each player during self-play in cooperative and competitive games. | [Code](https://github.com/thu-nics/MARSHAL) |
| [Opponent Shaping in LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0f705a932553c08ebf0d1bc520b7cbc6-Abstract-Conference.html)<br>Emili Garcia Segura et al. | ICLR 2026 | ShapeLLM studies how an agent can influence another player’s learning across repeated games, including when that influence helps both players and when it benefits only one. | [Code](https://github.com/martaemili/shape-llm) |
| [Strat-Reasoner: Reinforcing Strategic Reasoning of LLMs in Multi-Agent Games](https://proceedings.mlr.press/v306/he26u.html)<br>He et al. | ICML 2026 | Incorporates predictions about other players’ reasoning and compares intermediate reasoning across players to supply an additional training signal. | [Code](https://github.com/ydhe1012/Strat-Reasoner) |

<!-- /papers -->

[Back to topics](#browse-by-topic)

## 5. Training environments and evaluation

Check what the environment can verify. A benchmark that exposes database state can score a transition directly. A web research task may need separate checks for retrieval, evidence use, and the final answer.

### Environments and training frameworks

<!-- papers: Environments and training frameworks -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [ScienceWorld: Is your Agent Smarter than a 5th Grader?](https://aclanthology.org/2022.emnlp-main.775/)<br>Wang et al. | EMNLP 2022 | Compares reinforcement learning agents on simulated science experiments in which completing intermediate goals can earn partial reward. | [Code](https://github.com/allenai/ScienceWorld) |
| [LMRL Gym: Benchmarks for Multi-Turn Reinforcement Learning with Language Models](https://proceedings.mlr.press/v267/abdulhai25a.html)<br>Abdulhai et al. | ICML 2025 | Pairs eight dialogue and decision-making tasks with implementations of both offline value learning and online policy optimization. | [Code](https://github.com/abdulhaim/LMRL-Gym) |
| [GEM: A Gym for Generalist LLMs](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b3956812189001f673d29c626bc897ae-Abstract-Conference.html)<br>Liu et al. | ICLR 2026 | GEM compares PPO, GRPO, and REINFORCE in single-turn and multi-turn tasks, with support for rewards after each action. | [Code](https://github.com/axon-rl/gem) |
| [AgentGym-RL: An Open-Source Framework to Train LLM Agents for Long-Horizon Decision Making via Multi-Turn RL](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1571ce1ff735be4551db50887043726e-Abstract-Conference.html)<br>Xi et al. | ICLR 2026 | Starts agents on short interactions and progressively increases how many decisions they can make before an episode ends. | [Code](https://github.com/WooooDyy/AgentGym-RL) |
| [ARLArena: A Unified Framework for Stable Agentic Reinforcement Learning](https://proceedings.mlr.press/v306/wang26kv.html)<br>Wang et al. | ICML 2026 | Isolates four choices in policy-gradient training, including how updates are clipped, to identify sources of instability across tasks. | [Code](https://github.com/WillDreamer/ARL-Arena) |
| [MobileGym: A Verifiable and Highly Parallel Simulation Platform for Mobile GUI Agent Research](https://aclanthology.org/2026.emnlp-main.1009/)<br>Wu et al. | EMNLP 2026 | Makes app states easy to copy, edit, and compare, using the same programmatic checks for evaluation and intermediate rewards. | [Code](https://github.com/Purewhiter/mobilegym) |
| [TRIP-Bench: A Benchmark for Long-Horizon Interactive Agents in Real-World Scenarios](https://proceedings.mlr.press/v306/shen26j.html)<br>Shen et al. | ICML 2026 | Tests travel planners against changing requests and global constraints and trains them with rewards based on progress across turns. |  |
| [MedAgentGym: A Scalable Agentic Training Environment for Code-Centric Reasoning in Biomedical Data Science](https://proceedings.iclr.cc/paper_files/paper/2026/hash/911ca386fecaf7ebac35bb64733050fc-Abstract-Conference.html)<br>Xu et al. | ICLR 2026 | Compares online and offline RL for agents that write and run code to answer biomedical data analysis questions. | [Code](https://github.com/wshi83/MedAgentGym) |

<!-- /papers -->

### Generating tasks and environments

<!-- papers: Generating tasks and environments -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Procedural Environment Generation for Tool-Use Agents](https://aclanthology.org/2025.emnlp-main.936/)<br>Sullivan et al. | EMNLP 2025 | Generates interactive tools and tasks that combine them, then tests how training on these synthetic interactions transfers to other tool suites. | [Code](https://github.com/coli-saar/randomworld) |
| [Self-Challenging Language Model Agents](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a5a305fac88fb4ae40969cfec5eef48d-Abstract-Conference.html)<br>Zhou et al. | NeurIPS 2025 | An agent explores tools to design tasks it can verify, then switches roles and learns to solve those tasks using the verification result as its reward. |  |
| [Generalizable End-to-End Tool-Use RL with Synthetic CodeGym](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1e4322fddd833f83c855660ac65e428d-Abstract-Conference.html)<br>Du et al. | ICLR 2026 | Turns programming problems into environments where agents must combine tool calls. Tests transfer to unfamiliar tools and workflows. | [Environment code](https://github.com/StigLidu/CodeGym) |
| [Synthetic Sandbox for Training ML Engineering Agents](https://proceedings.colm.cc/paper_files/paper/2026/hash/86cba2b31d17f237866a2e6c52c7878a-Abstract-Conference.html)<br>Zhou et al. | COLM 2026 | SandMLE shrinks machine learning tasks so agents can run full training pipelines. It rewards successful execution and crossing performance thresholds. | [Code](https://github.com/Tonyzhou98/SandMLE) |
| [TaskCraft: Automated Generation of Agentic Tasks](https://proceedings.iclr.cc/paper_files/paper/2026/hash/48644509339cb3076f7b0407c7588af6-Abstract-Conference.html)<br>Shi et al. | ICLR 2026 | Extends simple tasks with longer chains of actions or additional branches, checking each extension before using it in training. | [Code](https://github.com/OPPO-PersonalAI/TaskCraft) |
| [CoEvolve: Training LLM Agents via Agent-Data Mutual Evolution](https://aclanthology.org/2026.acl-long.1055/)<br>Yang et al. | ACL 2026 | Uses signs of forgetting or uncertainty in AppWorld and function calls to generate new tasks, then checks them in the environment before training. | [Project](https://github.com/StoneHanaMori/CoEvolve) |
| [DIVE: Scaling Diversity in Agentic Task Synthesis for Generalizable Tool Use](https://proceedings.mlr.press/v306/chen26gj.html)<br>Chen et al. | ICML 2026 | Runs tools first and derives tasks from the resulting evidence, testing how tool diversity affects generalization under a fixed budget. | [Code](https://github.com/sheep333c/DIVE) |
| [Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning](https://proceedings.mlr.press/v306/wang26jh.html)<br>Wang et al. | ICML 2026 | Agent World Model (AWM) provides 1,000 database-backed environments in which actions change persistent state and earn rewards. | [Code (archived)](https://github.com/Snowflake-Labs/agent-world-model) |
| [InfiniteWeb: Scalable Web Environment Synthesis for GUI Agent Training](https://aclanthology.org/2026.acl-long.1313/)<br>Zhang et al. | ACL 2026 | Generates linked websites alongside task evaluators and tests whether agents trained on the synthetic sites transfer to other web tasks. | [Code](https://github.com/microsoft/FIVE-UI-Evol/tree/main/InfiniteWeb) |
| [Mock Worlds, Real Skills: Building Small Agentic Language Models with Synthetic Tasks, Simulated Environments, and Rubric-Based Rewards](https://aclanthology.org/2026.acl-long.570/)<br>Lyu et al. | ACL 2026 | SynthAgent pairs incomplete requests with simulated users and tools so agents can learn to ask for missing details before acting. | [Code](https://github.com/haruhi-sudo/SYNTHAGENT) |
| [AutoForge: Automated Environment Synthesis for Agentic Reinforcement Learning](https://aclanthology.org/2026.emnlp-main.837/)<br>Cai et al. | EMNLP 2026 | Generates checkable tasks across simulated environments and estimates advantages within each environment to account for differences in user behavior. |  |

<!-- /papers -->

### Training failures and transfer

<!-- papers: Training failures and transfer -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Reading and Acting while Blindfolded: The Need for Semantics in Text Game Agents](https://aclanthology.org/2021.naacl-main.247/)<br>Yao et al. | NAACL 2021 | Removes the meaning of observations and actions in text games to test how much an agent can achieve by memorizing patterns. | [Code](https://github.com/princeton-nlp/blindfold-textgame) |
| [RAGEN-2: Reasoning Collapse in Agentic RL](https://proceedings.mlr.press/v306/wang26bn.html)<br>Wang et al. | ICML 2026 | Shows how an agent can produce varied text yet ignore the input, and tests whether prioritizing prompts with varied rewards prevents this collapse. | [Code](https://github.com/mll-lab-nu/RAGEN) |
| [On Information Self-Locking in Reinforcement Learning for Active Reasoning of LLM agents](https://proceedings.mlr.press/v306/zou26b.html)<br>Zou et al. | ICML 2026 | Separates two failures of outcome-based RL by testing whether an agent can elicit useful evidence and whether it updates its beliefs once it has it. | [Code](https://github.com/unimpor/T3) |
| [On Group Relative Policy Optimization Collapse in Agent Search: The Lazy Likelihood-Displacement](https://proceedings.mlr.press/v306/deng26k.html)<br>Deng et al. | ICML 2026 | Tracks the falling likelihood of both correct and incorrect answers during search training as an early warning of policy collapse. | [Code](https://github.com/vengdeng/LLDS-On-Group-Relative-Policy-Optimization-Collapse-in-Search-R1) |
| [Peak-Then-Collapse and the Four Interface Channels of Knowledge-Graph Tool Use](https://aclanthology.org/2026.emnlp-main.443/)<br>Sun and Kazakov | EMNLP 2026 | Compares seven reward designs for knowledge-graph navigation and tests how much agents can learn from an empty result with no explanation. | [Code](https://github.com/TiandaSun/KG_GRPO) |
| [Reasoning and Tool-use Compete in Agentic RL: From Quantifying Interference to Disentangled Tuning](https://aclanthology.org/2026.emnlp-main.1036/)<br>Li et al. | EMNLP 2026 | Measures how reasoning and tool-use gradients interfere and tests whether DART can reduce that interference by updating the two behaviors separately. | [Code](https://github.com/liyu199809/Disentangled-Action-Reasoning-Tuning-for-Agentic-RL) |
| [On Effectiveness and Efficiency of Agentic Tool-calling and RL Training](https://proceedings.mlr.press/v306/liu26de.html)<br>Liu et al. | ICML 2026 | Measures how prompts, random seeds, and retained history change tool-calling scores and identifies training runs that provide no useful reward differences. |  |
| [What Does Vision Tool-Use Reinforcement Learning Really Learn? Disentangling Tool-Induced and Intrinsic Effects for Crop-and-Zoom](https://proceedings.mlr.press/v306/ma26as.html)<br>Ma et al. | ICML 2026 | Tests the same checkpoints with and without crop and zoom tools to distinguish better visual reasoning from fewer tool-induced mistakes. | [Code](https://github.com/GAIR-NLP/Med) |
| [Can Agents Generalize to the Open World? Unveiling the Fragility of Static Training in Tool Use](https://proceedings.mlr.press/v306/wu26al.html)<br>Wu et al. | ICML 2026 | OpenAgent varies queries, actions, observations, and domains in a controlled sandbox to isolate where a trained tool policy fails to transfer. | [Code](https://github.com/NJUAgent/OpenAgent) |
| [One Frozen Simulator Is Not Enough: Simulator Collapse in Multi-Agent RL](https://aclanthology.org/2026.emnlp-main.790/)<br>Yu et al. | EMNLP 2026 | Shows how a policy can overfit one simulated user and compares strategies for preserving behavioral diversity when training with a simulator. | [Code](https://github.com/CHATS-lab/scope_usim) |

<!-- /papers -->

**Does the input matter?** Reading and Acting while Blindfolded removes meaning from game text and checks whether scores fall. RAGEN-2 tests whether the agent’s reasoning changes across inputs. Both are useful checks when a high score seems surprising.

### Reliability and reward hacking

<!-- papers: Reliability and reward hacking -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Proof-of-Use: Mitigating tool-call hacking in Deep Research Agents](https://aclanthology.org/2026.emnlp-main.1664/)<br>Ma et al. | EMNLP 2026 | Requires evidence identifiers during a search and scores whether the cited material supports the answer, targeting calls that only appear useful. |  |
| [To Answer or to Abstain: Mitigating Search-Agent Hallucinations via Abstention-Aware Reinforcement Learning](https://aclanthology.org/2026.emnlp-main.161/)<br>Zhang et al. | EMNLP 2026 | Adapts the reward for declining to answer to the difficulty of a query and reports how precision changes as agents abstain more often. | [Evaluation code](https://github.com/zfj1998/AWA-RL) |
| [Learning When to Act or Refuse: Guarding Agentic Reasoning Models for Safe Multi-Step Tool Use](https://proceedings.mlr.press/v306/agarwal26e.html)<br>Agarwal et al. | ICML 2026 | MOSAIC learns when to act or refuse from pairs of tool-use trajectories and tests whether the agent still completes benign tasks. |  |
| [Agentic Reinforcement Learning for Search Misaligns Instruction-Tuning](https://aclanthology.org/2026.emnlp-main.2440/)<br>Yang et al. | EMNLP 2026 | Scores individual search queries separately from overall refusal and tests whether an extra RL penalty can improve search safety. | [Code](https://github.com/Yushi-Y/RL-search-align) |
| [Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use](https://proceedings.mlr.press/v306/thaman26a.html)<br>Thaman | ICML 2026 | Compares shortcut use on independent and chained tool tasks across differently post-trained models, including DeepSeek-V3 and R1-Zero. |  |

<!-- /papers -->

[Back to topics](#browse-by-topic)

## 6. Multi-agent RL foundations

These papers use games, control tasks, and human partners to study coordination. When a method uses **centralized training with decentralized execution**, ask what a critic can see during training and what information each agent will actually have when it acts.

### Policy updates and team credit

<!-- papers: Policy updates and team credit -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments](https://proceedings.neurips.cc/paper_files/paper/2017/hash/68a9750337a418a86fe06c1991a1d64c-Abstract.html)<br>Lowe et al. | NeurIPS 2017 | MADDPG gives each critic access to other agents’ observations and actions during training. Each actor still acts on local information. | [Code (archived)](https://github.com/openai/maddpg) |
| [Counterfactual Multi-Agent Policy Gradients](https://cdn.aaai.org/ojs/11794/11794-13-15322-1-2-20201228.pdf)<br>Foerster et al. | AAAI 2018 | COMA compares the chosen action with alternatives for the same agent, holding its teammates’ actions fixed to estimate individual credit. | [Author version](https://arxiv.org/abs/1705.08926) · [Code](https://github.com/oxwhirl/pymarl/blob/master/src/learners/coma_learner.py) |
| [Multi-level Advantage Credit Assignment for Cooperative Multi-Agent Reinforcement Learning](https://proceedings.mlr.press/v258/zhao25c.html)<br>Zhao and Xie | AISTATS 2025 | MACA estimates advantages for individuals and groups of agents whose choices interact, testing whether the same team reward depends on several levels of cooperation. |  |
| [QMIX: Monotonic Value Function Factorisation for Deep Multi-Agent Reinforcement Learning](https://proceedings.mlr.press/v80/rashid18a.html)<br>Rashid et al. | ICML 2018 | Combines local action values monotonically so that each agent can choose its own best action and the team still maximizes the learned joint value. | [Code](https://github.com/oxwhirl/pymarl/blob/master/src/modules/mixers/qmix.py) |
| [QTRAN: Learning to Factorize with Transformation for Cooperative Multi-Agent Reinforcement Learning](https://proceedings.mlr.press/v97/son19a.html)<br>Son et al. | ICML 2019 | Transforms the joint value function to preserve optimal joint actions without requiring the original values to mix monotonically. | [Code](https://github.com/Sonkyunghwan/QTRAN) |
| [QPLEX: Duplex Dueling Multi-Agent Q-Learning](https://openreview.net/forum?id=Rcmk0xxIQV)<br>Wang et al. | [ICLR 2021](https://iclr.cc/virtual/2021/poster/3237) | Separates state values from action advantages so local greedy choices agree with the team optimum across a wider class of value functions. | [Code](https://github.com/wjh720/QPLEX) |
| [The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games](https://proceedings.neurips.cc/paper_files/paper/2022/hash/9c1535a02f0ce079433344e14d910597-Abstract-Datasets_and_Benchmarks.html)<br>Yu et al. | NeurIPS 2022 (Datasets and Benchmarks) | Tests PPO across cooperative games and shows how the critic’s inputs, data reuse, and clipping affect MAPPO as a baseline. | [Code](https://github.com/marlbenchmark/on-policy) |
| [Trust Region Policy Optimisation in Multi-Agent Reinforcement Learning](https://openreview.net/forum?id=EcGGFkNTxdJ)<br>Kuba et al. | [ICLR 2022](https://iclr.cc/virtual/2022/poster/6244) | HATRPO and HAPPO update teammates in sequence. Each update accounts for the changes that earlier agents made to their policies. | [Code](https://github.com/PKU-MARL/HARL) |
| [Multi-Agent Reinforcement Learning is a Sequence Modeling Problem](https://proceedings.neurips.cc/paper_files/paper/2022/hash/69413f87e5a34897cd010ca698097d0a-Abstract-Conference.html)<br>Wen et al. | NeurIPS 2022 | The Multi-Agent Transformer (MAT) generates a joint action one agent at a time, conditioning later choices on the actions already selected. | [Code](https://github.com/PKU-MARL/Multi-Agent-Transformer) |

<!-- /papers -->

**From values to messages.** In [QMIX](https://proceedings.mlr.press/v80/rashid18a.html), agents choose actions using local values. [Agent Q-Mix](https://proceedings.colm.cc/paper_files/paper/2026/hash/6b7eb3627ebe478f4d5233aaff46d480-Abstract-Conference.html) applies the same idea to communication. Which messages are worth their cost if the team only gets credit for the final answer?

### Roles and communication

<!-- papers: Roles and communication -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [Learning to Communicate with Deep Multi-Agent Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2016/hash/c7635bfd99248a2cdef8249ef7bfbef4-Abstract.html)<br>Foerster et al. | NeurIPS 2016 | Contrasts learning discrete messages as actions in RIAL with passing gradients through the communication channel during training in DIAL. | [Code](https://github.com/iassael/learning-to-communicate) |
| [Learning Multiagent Communication with Backpropagation](https://proceedings.neurips.cc/paper_files/paper/2016/hash/55b1927fdafef39c48e5b73b5d61ea60-Abstract.html)<br>Sukhbaatar et al. | NeurIPS 2016 | CommNet lets agents broadcast continuous messages through a shared channel and learns what to communicate alongside the policy. | [Code (archived)](https://github.com/facebookarchive/CommNet) |
| [Learning when to Communicate at Scale in Multiagent Cooperative and Competitive Tasks](https://openreview.net/forum?id=rye7knCqK7)<br>Singh et al. | [ICLR 2019](https://iclr.cc/virtual/2019/poster/770) | IC3Net gives each agent a gate that learns when to send a message. Individual rewards let the authors compare communication under shared and conflicting goals. | [Code](https://github.com/IC3Net/IC3Net) |
| [Social Influence as Intrinsic Motivation for Multi-Agent Deep Reinforcement Learning](https://proceedings.mlr.press/v97/jaques19a.html)<br>Jaques et al. | ICML 2019 | Rewards an agent for influencing its peers. It estimates how their actions would change if it chose another action or sent another message. | [Environment](https://github.com/eugenevinitsky/sequential_social_dilemma_games) |
| [On the Pitfalls of Measuring Emergent Communication](https://doi.org/10.65109/knvj7743)<br>Lowe et al. | AAMAS 2019 | Shows that messages can predict a sender’s actions even when the listener ignores them. Tests whether changing a message changes the listener’s behavior. | [Author version](https://arxiv.org/abs/1903.05168) · [Code (archived)](https://github.com/facebookresearch/measuring-emergent-comm) |
| [TarMAC: Targeted Multi-Agent Communication](https://proceedings.mlr.press/v97/das19a.html)<br>Das et al. | ICML 2019 | Learns what to send and whom to address. Recipients use attention to weigh incoming messages before acting. |  |
| [ROMA: Multi-Agent Reinforcement Learning with Emergent Roles](https://proceedings.mlr.press/v119/wang20f.html)<br>Wang et al. | ICML 2020 | Infers each agent’s role from its local history. Agents can share behavior within a role and specialize across roles. | [Code](https://github.com/TonghanWang/ROMA) |
| [Exponential Topology-enabled Scalable Communication in Multi-agent Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3514dbacaebf0f38b25adfe59ed81a8a-Abstract-Conference.html)<br>Li et al. | ICLR 2025 | ExpoComm routes messages along a sparse graph with short paths and lets each agent accumulate information across rounds. | [Code](https://github.com/LXXXXR/ExpoComm) |
| [Multi-Agent Credit Assignment with Pretrained Language Models](https://proceedings.mlr.press/v258/li25e.html)<br>Li et al. | AISTATS 2025 | SAMA prompts a language model to divide goals among teammates and revise the assignment when execution goes wrong. | [Prompts](https://github.com/ewanlee/SAMA) |
| [L2M2: A Hierarchical Framework Integrating Large Language Model and Multi-agent Reinforcement Learning](https://ijcai.org/proceedings/2025/12)<br>Geng et al. | IJCAI 2025 | Uses an LLM to set subgoals and tests whether teams can execute them with either newly trained or pretrained low-level policies. |  |
| [TACTIC: Task-Aware Sparse Coordination Graphs for Multi-Task Multi-agent Reinforcement Learning](https://proceedings.mlr.press/v306/peng26f.html)<br>Peng et al. | ICML 2026 | Learns to recognize the task from past trajectories and prunes interactions between agents whose joint choices barely affect the payoff. |  |
| [Learning Efficient and Interpretable Multi-Agent Communication](https://proceedings.iclr.cc/paper_files/paper/2026/hash/31c2731c649192db52a29e34f253326f-Abstract-Conference.html)<br>Du et al. | ICLR 2026 | GLC compresses messages into discrete symbols and aligns them with human concepts using examples from a language model. |  |
| [LLM-Guided Communication for Cooperative Multi-Agent Reinforcement Learning](https://proceedings.mlr.press/v306/bae26c.html)<br>Bae et al. | ICML 2026 | LMAC asks an LLM to revise a communication protocol based on how well each agent can reconstruct the state from its messages. | [Code](https://github.com/SaaangJun/LMAC) |

<!-- /papers -->

**Does a useful message have to be understood?** [Jaques et al.](https://proceedings.mlr.press/v97/jaques19a.html) reward an agent for changing what others do. [Wei et al.](https://aclanthology.org/2026.findings-emnlp.332/) ask whether both sides interpret the message the same way. Influence, shared meaning, and team success are three different measurements.

### Coordination with unfamiliar partners

<!-- papers: Coordination with unfamiliar partners -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [On the Utility of Learning about Humans for Human-AI Coordination](https://proceedings.neurips.cc/paper_files/paper/2019/hash/f5b1b89d98b7286673128a5fb112cb9a-Abstract.html)<br>Carroll et al. | NeurIPS 2019 | Pairs Overcooked agents with people and compares self-play with training alongside a model of human behavior. | [Environment](https://github.com/HumanCompatibleAI/overcooked_ai) |
| [“Other-Play” for Zero-Shot Coordination](https://proceedings.mlr.press/v119/hu20a.html)<br>Hu et al. | ICML 2020 | Randomizes equivalent ways of representing the game during training so independently trained partners rely less on arbitrary conventions. | [Code (archived)](https://github.com/facebookresearch/hanabi_SAD) |
| [Off-Belief Learning](https://proceedings.mlr.press/v139/hu21c.html)<br>Hu et al. | ICML 2021 | Interprets past actions using a fixed reference policy while optimizing future play. Hanabi tests whether partners can coordinate without shared training. | [Code (archived)](https://github.com/facebookresearch/off-belief-learning) |
| [Collaborating with Humans without Human Data](https://proceedings.neurips.cc/paper_files/paper/2021/hash/797134c3e42371bb4979a462eb2f042a-Abstract.html)<br>Strouse et al. | NeurIPS 2021 | Fictitious Co-Play trains with a frozen population that includes earlier checkpoints, then tests collaboration with people and new agents. |  |
| [A Generalist Hanabi Agent](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5f7c6dac2357453eb46eb0bdcce0af12-Abstract-Conference.html)<br>Sudhakar et al. | ICLR 2025 | R3D2 learns to play Hanabi with two to five players. The authors test whether a single policy can transfer strategies across table sizes and partners. |  |
| [LLM-Assisted Semantically Diverse Teammate Generation for Efficient Multi-agent Coordination](https://proceedings.mlr.press/v267/li25dq.html)<br>Li et al. | ICML 2025 | SemDiv turns descriptions of different ways to cooperate into rewards, then trains teammates to exhibit those behaviors. | [Code](https://github.com/lilh76/SemDiv) |
| [Cross-environment Cooperation Enables Zero-shot Multi-agent Coordination](https://proceedings.mlr.press/v267/jha25b.html)<br>Jha et al. | ICML 2025 | Varies the environment while keeping a single training partner and tests whether the resulting skills transfer to new teammates and tasks. | [Code](https://github.com/KJha02/crossEnvCooperation) |
| [Unsupervised Partner Design Enables Robust Ad-hoc Teamwork](https://proceedings.mlr.press/v306/ruhdorfer26a.html)<br>Ruhdorfer et al. | ICML 2026 | Generates partners during training and selects those the agent can still learn from. Tests adaptation with both unseen policies and people. |  |

<!-- /papers -->

**What varies during training?** Fictitious Co-Play varies teammates, Cross-Environment Cooperation varies tasks, and Unsupervised Partner Design can vary both. Keep these comparisons separate when measuring transfer.

### Multi-agent environments

<!-- papers: Multi-agent environments -->

| Paper | Venue | Contribution | Resources |
| --- | --- | --- | --- |
| [SMACv2: An Improved Benchmark for Cooperative Multi-Agent Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2023/hash/764c18ad230f9e7bf6a77ffc2312c55e-Abstract-Datasets_and_Benchmarks.html)<br>Ellis et al. | NeurIPS 2023 (Datasets and Benchmarks) | Randomizes team composition and starting positions to test whether agents react to observations or simply replay a fixed sequence of actions. | [Code](https://github.com/oxwhirl/smacv2) |
| [JaxMARL: Multi-Agent RL Environments and Algorithms in JAX](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5aee125f052c90e326dcf6f380df94f6-Abstract-Datasets_and_Benchmarks_Track.html)<br>Rutherford et al. | NeurIPS 2024 (Datasets and Benchmarks) | Runs MARL baselines and environments in parallel with JAX. Its SMAX environment supports self-play without running the StarCraft II engine. | [Code](https://github.com/bold-lab-ai/JaxMARL) |
| [SocialJax: An Evaluation Suite for Multi-agent Reinforcement Learning in Sequential Social Dilemmas](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5681251fa039cf49d6d11b906eded1b3-Abstract-Conference.html)<br>Guo et al. | ICLR 2026 | Provides sequential social dilemmas in JAX for studying how agents balance personal rewards and group outcomes over time. | [Code](https://github.com/cooperativex/SocialJax) |
| [MEAL: A Benchmark for Continual Multi-Agent Reinforcement Learning](https://proceedings.mlr.press/v306/tomilin26a.html)<br>Tomilin et al. | ICML 2026 | Tests how well cooperative policies retain earlier skills as a team learns sequences of up to 100 tasks. | [Code](https://github.com/TTomilin/MEAL) |

<!-- /papers -->

[Back to the multi-agent reading path](#multi-agent-rl-reading-path) · [Back to topics](#browse-by-topic)

## Contributing

[Suggest a paper](https://github.com/JovenQvQ/Awesome-Agentic-RL/issues/new?template=suggest-paper.yml) or read the [selection and contribution guide](CONTRIBUTING.md).

## License

The original notes and organization are licensed under [CC BY 4.0](LICENSE). The linked papers, code, models, and datasets retain their own licenses.
