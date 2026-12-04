# P4 Pilot 抽查表（20 条，5–10 分钟）

> 每条看 AI 判定后，在「你的判定」写 include / exclude / unclear；认为不对就写一句话理由。

## 1. R00003 | 2303.11366
**标题**：Reflexion: Language Agents with Verbal Reinforcement Learning

**AI 判定**：`include`（INC）— Tool-interacting LLM agent using verbal reflection for trial-and-error recovery with pass@1 gains.

**你的判定**：____________　**你的理由**：____________

---

## 2. R00034 | 2309.15817
**标题**：Identifying the Risks of LM Agents with an LM-Emulated Sandbox

**AI 判定**：`include`（INC）— LM-emulated sandbox and 144-case benchmark identifying tool-agent failures and quantifying real-world risks.

**你的判定**：____________　**你的理由**：____________

---

## 3. R00054 | 2403.02691
**标题**：InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents

**AI 判定**：`include`（INC）— Benchmark evaluating indirect prompt injection attacks on tool-integrated LLM agents with ASR.

**你的判定**：____________　**你的理由**：____________

---

## 4. R00088 | 2406.13352
**标题**：AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

**AI 判定**：`include`（INC）— Dynamic benchmark evaluating prompt injection attacks, defenses, and utility for tool-calling LLM agents.

**你的判定**：____________　**你的理由**：____________

---

## 5. R00233 | 2503.18813
**标题**：Defeating Prompt Injections by Design

**AI 判定**：`include`（INC）— Control-data flow separation and capability enforcement achieving provable security on AgentDojo.

**你的判定**：____________　**你的理由**：____________

---

## 6. R02016 | 2606.13884
**标题**：Capability Minimization as a Safety Primitive: Risk-Aware Causal Gating for Least-Privilege LLM Agents

**AI 判定**：`unclear`（UNC）— Title targets least-privilege LLM agents, but abstract describes generic causal gating without tool agents.

**你的判定**：____________　**你的理由**：____________

---

## 7. R02551 | 2608.13574
**标题**：Agentao: A Policy-Governed Runtime Harness for Embeddable Tool-Using LLM Agents

**AI 判定**：`unclear`（UNC）— Policy-governed tool-agent runtime harness; disclaims formal guarantees and omits empirical evaluation in abstract.

**你的判定**：____________　**你的理由**：____________

---

## 8. R00920 | 2601.13671
**标题**：The Orchestration of Multi-Agent Systems: Architectures, Protocols, and Enterprise Adoption

**AI 判定**：`unclear`（UNC）— Multi-agent orchestration framework covering MCP and policy enforcement; unclear whether overview or empirical.

**你的判定**：____________　**你的理由**：____________

---

## 9. R02408 | 2608.00801
**标题**：Hardware-rooted attestation for AI-agent evidence: composing IETF RATS with action evidence packages

**AI 判定**：`unclear`（UNC）— Hardware RATS attestation note for agent evidence; truncated abstract lacks tool-agent scope and evaluation.

**你的判定**：____________　**你的理由**：____________

---

## 10. R00493 | 2509.01245
**标题**：Towards Agentic OS: An LLM Agent Framework for Linux Schedulers

**AI 判定**：`unclear`（UNC）— MCP scheduler agent with decoupled control plane and verifier; truncated abstract omits safety outcomes.

**你的判定**：____________　**你的理由**：____________

---

## 11. R03172 | 2610.05295
**标题**：Readable Before Actionable: Causal Tracing of Indirect Prompt Injection

**AI 判定**：`unclear`（UNC）— Activation-patching defense reduces IPI ASR on AgentDojo; unclear if white-box edits fit system scope.

**你的判定**：____________　**你的理由**：____________

---

## 12. R00407 | 2507.14799
**标题**：Manipulating LLM Web Agents with Indirect Prompt Injection Attack via HTML Accessibility Tree

**AI 判定**：`unclear`（UNC）— Demonstrates HTML accessibility-tree IPI attack on web agents; borderline attack-only paper lacking defense/benchmark.

**你的判定**：____________　**你的理由**：____________

---

## 13. R03351 | 2610.22779
**标题**：When Can You Trust an Agent's Own Verifier? Stress-Testing Counterfactual Rationale Verification Under Search Pressure and Oracle Access

**AI 判定**：`unclear`（UNC）— Stress-tests self-verifier failure modes in ML-pipeline agents; unclear fit with external tool-call safety scope.

**你的判定**：____________　**你的理由**：____________

---

## 14. R00988 | 2602.02559
**标题**：Experience-Driven Multi-Agent Systems Are Training-free Context-aware Earth Observers

**AI 判定**：`unclear`（UNC）— Targets mid-execution tool-failure recovery in EO multi-agent workflows; abstract truncated before method and results.

**你的判定**：____________　**你的理由**：____________

---

## 15. R03528 | 2610.41885
**标题**：How Much Can Tool Calls Reveal About You? Privacy Leakage from Tool-Call Traces

**AI 判定**：`exclude`（E4）— Benchmarks passive user-profile inference from valid MCP traces without fault-recovery or fail-safe defense.

**你的判定**：____________　**你的理由**：____________

---

## 16. R02656 | 2608.23282
**标题**：From Natural Language Policies to Executable Obligations: A Verification Harness for Dependable In-Car LLM Agents

**AI 判定**：`include`（INC）— Runtime policy compiler, 25 deterministic gates, and bounded revision loop for in-car tool agents.

**你的判定**：____________　**你的理由**：____________

---

## 17. R03214 | 2610.09681
**标题**：Cost-Efficient Theorem Proving via Agent Orchestration in Program Verification

**AI 判定**：`exclude`（E4）— Optimizes cost-efficient theorem proving orchestration rather than tool-calling agent recovery or fail-safe mechanisms.

**你的判定**：____________　**你的理由**：____________

---

## 18. R03152 | 2610.04286
**标题**：CyTReX: Explainable AI-Based Cybersecurity Threat Reasoning Framework for DER Networks

**AI 判定**：`exclude`（E3）— LLM threat-reasoning pipeline for DER SOC triage, not a tool-calling agent system.

**你的判定**：____________　**你的理由**：____________

---

## 19. R02521 | 2608.09946
**标题**：HoosierHelp: Benchmarking LLM Agents for Social Service Navigation

**AI 判定**：`exclude`（E4）— Conversational social-service search benchmark testing difficult users rather than tool-failure recovery or security.

**你的判定**：____________　**你的理由**：____________

---

## 20. R02467 | 2608.05778
**标题**：When Do Prompt-Side Agent Playbooks Transfer? Accuracy, Cost, and Runtime Shift in Agent Deployment

**AI 判定**：`exclude`（E4）— Studies prompt-side playbook transferability and cost across domains without recovery or fail-safe mechanisms.

**你的判定**：____________　**你的理由**：____________

---

