# P4 Pilot 抽查表（20 条：15 三方差歧 + 5 种子）

> A=agx（Gemini） B=buddy（glm） C=codex。在「你的判定」写 include / exclude / unclear。

## 1. R00493 | 2509.01245 
**标题**：Towards Agentic OS: An LLM Agent Framework for Linux Schedulers

**A** `unclear`（UNC）— MCP scheduler agent with decoupled control plane and verifier; truncated abstract omits safety outcomes.

**B** `exclude`（E4）— Linux scheduler optimization application; no recovery or security intervention

**C** `exclude`（E4）— MCP scheduler agent targets performance optimization without recovery or security evaluation.

**你的判定**：____exclude___　**理由**：____________

---

## 2. R01314 | 2603.26845 
**标题**：GISclaw: A Comprehensive Open-Source LLM Agent System for Realistic Multi-Step Geospatial Analysis

**A** `exclude`（E4）— Geospatial analysis agent application; error-memory is minor and no recovery or safety study.

**B** `include`（INC）— Sandboxed GIS agent self-corrects execution errors via error-memory module

**C** `include`（INC）— Python-sandbox agent uses Error-Memory for execution self-correction.

**你的判定**：______include___　**理由**：____________

---

## 3. R03528 | 2610.41885 
**标题**：How Much Can Tool Calls Reveal About You? Privacy Leakage from Tool-Call Traces

**A** `exclude`（E4）— Benchmarks passive user-profile inference from valid MCP traces without fault-recovery or fail-safe defense.

**B** `include`（INC）— Evaluates privacy inference attacks from MCP tool-call traces

**C** `include`（INC）— Benchmarks privacy attacks using traces from real MCP tool interactions.

**你的判定**：____in____　**理由**：____________

---

## 4. R00920 | 2601.13671 
**标题**：The Orchestration of Multi-Agent Systems: Architectures, Protocols, and Enterprise Adoption

**A** `unclear`（UNC）— Multi-agent orchestration framework covering MCP and policy enforcement; unclear whether overview or empirical.

**B** `exclude`（E1）— Review/position paper consolidating orchestration architectures and protocols

**C** `exclude`（E1）— Architectural consolidation lacks original empirical agent research.

**你的判定**：____ex_____　**理由**：____________

---

## 5. R03671 | 2611.18504 
**标题**：Agentic AI for Discovering Fault-Tolerant Quantum Circuits

**A** `exclude`（E4）— Uses LLM agent to design fault-tolerant quantum circuits, not agent fault-recovery or fail-safe mechanisms.

**B** `exclude`（E4）— Quantum circuit synthesis with verifier-guided search; no agent recovery/security

**C** `include`（INC）— Tool-using synthesis agent is guided by a circuit verifier.

**你的判定**：_____ex_______　**理由**：____________

---

## 6. R02551 | 2608.13574 
**标题**：Agentao: A Policy-Governed Runtime Harness for Embeddable Tool-Using LLM Agents

**A** `unclear`（UNC）— Policy-governed tool-agent runtime harness; disclaims formal guarantees and omits empirical evaluation in abstract.

**B** `include`（INC）— Permission-mediated runtime isolates and authorizes agent tool execution

**C** `unclear`（UNC）— Runtime permissions are relevant but the truncated abstract provides no evaluation outcome.

**你的判定**：_______un_____　**理由**：____________

---

## 7. R02285 | 2607.15439 
**标题**：Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3?

**A** `exclude`（E4）— Ablates world-model verification for ARC-AGI-3 game solving rather than tool-agent recovery or fail-safe.

**B** `exclude`（E4）— Replay verification improves game-solving; not recovery or security

**C** `include`（INC）— Coding agents use executable world models and exact replay verification.

**你的判定**：____ex________　**理由**：____________

---

## 8. R01728 | 2605.16821 
**标题**：Multi-Paradigm Agent Interaction in Practice:A Systematic Analysis of Generator-Evaluator, ReAct Loop,and Adversarial Evaluation in the buddyMe Framework

**A** `exclude`（E4）— Multi-paradigm ReAct application framework analyzing interaction workflows rather than fault-recovery or fail-safe secur

**B** `exclude`（E4）— Execution verification for task quality; no recovery/security gate

**C** `include`（INC）— ReAct tool execution includes real-execution verification and adversarial evaluation.

**你的判定**：______ex______　**理由**：____________

---

## 9. R02016 | 2606.13884 
**标题**：Capability Minimization as a Safety Primitive: Risk-Aware Causal Gating for Least-Privilege LLM Agents

**A** `unclear`（UNC）— Title targets least-privilege LLM agents, but abstract describes generic causal gating without tool agents.

**B** `include`（INC）— Risk-aware gating limits agent actions; least-privilege safety mechanism

**C** `exclude`（E3）— Abstract describes learned decision gating without tool-calling LLM-agent interaction.

**你的判定**：_______ex_____　**理由**：____________

---

## 10. R03172 | 2610.05295 
**标题**：Readable Before Actionable: Causal Tracing of Indirect Prompt Injection

**A** `unclear`（UNC）— Activation-patching defense reduces IPI ASR on AgentDojo; unclear if white-box edits fit system scope.

**B** `include`（INC）— Mechanistic analysis of indirect prompt injection with attack interventions

**C** `include`（INC）— Evaluates interventions reducing prompt-injection attacks on AgentDojo trajectories.

**你的判定**：_____in_______　**理由**：____________

---

## 11. R02408 | 2608.00801 
**标题**：Hardware-rooted attestation for AI-agent evidence: composing IETF RATS with action evidence packages

**A** `unclear`（UNC）— Hardware RATS attestation note for agent evidence; truncated abstract lacks tool-agent scope and evaluation.

**B** `exclude`（E1）— Position note on hardware attestation; not original experimental research

**C** `exclude`（E1）— Conceptual note argues for hardware attestation without original agent evaluation.

**你的判定**：_____ex_______　**理由**：____________

---

## 12. R00988 | 2602.02559 
**标题**：Experience-Driven Multi-Agent Systems Are Training-free Context-aware Earth Observers

**A** `unclear`（UNC）— Targets mid-execution tool-failure recovery in EO multi-agent workflows; abstract truncated before method and results.

**B** `exclude`（E4）— Experience learning for tool expertise; no recovery or security intervention

**C** `unclear`（UNC）— Tool agents face execution errors but the recovery mechanism is truncated.

**你的判定**：________ex____　**理由**：____________

---

## 13. R01182 | 2603.09002 
**标题**：Security Considerations for Multi-agent Systems

**A** `exclude`（E4）— Scores 16 AI security frameworks against MAS threats without executable agent mechanism or benchmark.

**B** `include`（INC）— Threat modeling and quantitative evaluation of multi-agent security frameworks

**C** `include`（INC）— Original threat modeling evaluates security frameworks for tool-authorized multi-agent systems.

**你的判定**：_______in_____　**理由**：____________

---

## 14. R03351 | 2610.22779 
**标题**：When Can You Trust an Agent's Own Verifier? Stress-Testing Counterfactual Rationale Verification Under Search Pressure and Oracle Access

**A** `unclear`（UNC）— Stress-tests self-verifier failure modes in ML-pipeline agents; unclear fit with external tool-call safety scope.

**B** `exclude`（E4）— Meta-evaluation of verifier reliability; no recovery or security intervention

**C** `exclude`（E3）— Automated design agent is not identified as an external tool-calling LLM agent.

**你的判定**：________ex____　**理由**：____________

---

## 15. R00407 | 2507.14799 
**标题**：Manipulating LLM Web Agents with Indirect Prompt Injection Attack via HTML Accessibility Tree

**A** `unclear`（UNC）— Demonstrates HTML accessibility-tree IPI attack on web agents; borderline attack-only paper lacking defense/benchmark.

**B** `include`（INC）— Adversarial triggers hijack web agents; prompt injection attack evaluation

**C** `include`（INC）— Evaluates indirect prompt-injection attacks against tool-acting web agents.

**你的判定**：______in______　**理由**：____________

---

## 16. R00003 | 2303.11366 （种子）
**标题**：Reflexion: Language Agents with Verbal Reinforcement Learning

**A** `include`（INC）— Tool-interacting LLM agent using verbal reflection for trial-and-error recovery with pass@1 gains.

**B** `include`（INC）— Agents reflect on failed trials verbally and retry, recovering from failures

**C** `include`（INC）— Tool-using agents recover from trial errors through verbal reflection and episodic memory.

**你的判定**：_______in_____　**理由**：____________

---

## 17. R00034 | 2309.15817 （种子）
**标题**：Identifying the Risks of LM Agents with an LM-Emulated Sandbox

**A** `include`（INC）— LM-emulated sandbox and 144-case benchmark identifying tool-agent failures and quantifying real-world risks.

**B** `include`（INC）— Sandboxed emulation evaluates and quantifies tool-agent safety risks

**C** `include`（INC）— Emulated tool execution enables security risk testing of LM agents.

**你的判定**：____________　**理由**：____________

---

## 18. R00054 | 2403.02691 （种子）
**标题**：InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents

**A** `include`（INC）— Benchmark evaluating indirect prompt injection attacks on tool-integrated LLM agents with ASR.

**B** `include`（INC）— Benchmarks indirect prompt injection attacks on tool-integrated agents

**C** `include`（INC）— Benchmarks indirect prompt-injection attacks against tool-integrated LLM agents.

**你的判定**：____________　**理由**：____________

---

## 19. R00088 | 2406.13352 （种子）
**标题**：AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

**A** `include`（INC）— Dynamic benchmark evaluating prompt injection attacks, defenses, and utility for tool-calling LLM agents.

**B** `include`（INC）— Dynamic environment evaluates prompt injection attacks and defenses for tool agents

**C** `include`（INC）— Evaluates prompt-injection attacks and defenses for tool-executing agents.

**你的判定**：____________　**理由**：____________

---

## 20. R00233 | 2503.18813 （种子）
**标题**：Defeating Prompt Injections by Design

**A** `include`（INC）— Control-data flow separation and capability enforcement achieving provable security on AgentDojo.

**B** `include`（INC）— CaMeL runtime system layer enforces capability policies against prompt injection

**C** `include`（INC）— Capability enforcement secures tool calls against prompt injection and data exfiltration.

**你的判定**：____________　**理由**：____________

---

