# P4 Pilot 抽查表（20 条：12 分歧 + 5 种子 + 3 随机）

> 每条看两个 AI 的判定（A=agx/Gemini，B=buddy），在「你的判定」写 include / exclude / unclear。

## 1. R00493 | 2509.01245 
**标题**：Towards Agentic OS: An LLM Agent Framework for Linux Schedulers

**A（agx）**：`unclear`（UNC）— MCP scheduler agent with decoupled control plane and verifier; truncated abstract omits safety outcomes.

**B（buddy）**：`exclude`（E4）— Linux scheduler optimization application; no recovery or security intervention

**你的判定**：____________　**你的理由**：____________

---

## 2. R01314 | 2603.26845 
**标题**：GISclaw: A Comprehensive Open-Source LLM Agent System for Realistic Multi-Step Geospatial Analysis

**A（agx）**：`exclude`（E4）— Geospatial analysis agent application; error-memory is minor and no recovery or safety study.

**B（buddy）**：`include`（INC）— Sandboxed GIS agent self-corrects execution errors via error-memory module

**你的判定**：____________　**你的理由**：____________

---

## 3. R03528 | 2610.41885 
**标题**：How Much Can Tool Calls Reveal About You? Privacy Leakage from Tool-Call Traces

**A（agx）**：`exclude`（E4）— Benchmarks passive user-profile inference from valid MCP traces without fault-recovery or fail-safe defense.

**B（buddy）**：`include`（INC）— Evaluates privacy inference attacks from MCP tool-call traces

**你的判定**：____________　**你的理由**：____________

---

## 4. R00920 | 2601.13671 
**标题**：The Orchestration of Multi-Agent Systems: Architectures, Protocols, and Enterprise Adoption

**A（agx）**：`unclear`（UNC）— Multi-agent orchestration framework covering MCP and policy enforcement; unclear whether overview or empirical.

**B（buddy）**：`exclude`（E1）— Review/position paper consolidating orchestration architectures and protocols

**你的判定**：____________　**你的理由**：____________

---

## 5. R02551 | 2608.13574 
**标题**：Agentao: A Policy-Governed Runtime Harness for Embeddable Tool-Using LLM Agents

**A（agx）**：`unclear`（UNC）— Policy-governed tool-agent runtime harness; disclaims formal guarantees and omits empirical evaluation in abstract.

**B（buddy）**：`include`（INC）— Permission-mediated runtime isolates and authorizes agent tool execution

**你的判定**：____________　**你的理由**：____________

---

## 6. R02016 | 2606.13884 
**标题**：Capability Minimization as a Safety Primitive: Risk-Aware Causal Gating for Least-Privilege LLM Agents

**A（agx）**：`unclear`（UNC）— Title targets least-privilege LLM agents, but abstract describes generic causal gating without tool agents.

**B（buddy）**：`include`（INC）— Risk-aware gating limits agent actions; least-privilege safety mechanism

**你的判定**：____________　**你的理由**：____________

---

## 7. R03172 | 2610.05295 
**标题**：Readable Before Actionable: Causal Tracing of Indirect Prompt Injection

**A（agx）**：`unclear`（UNC）— Activation-patching defense reduces IPI ASR on AgentDojo; unclear if white-box edits fit system scope.

**B（buddy）**：`include`（INC）— Mechanistic analysis of indirect prompt injection with attack interventions

**你的判定**：____________　**你的理由**：____________

---

## 8. R02408 | 2608.00801 
**标题**：Hardware-rooted attestation for AI-agent evidence: composing IETF RATS with action evidence packages

**A（agx）**：`unclear`（UNC）— Hardware RATS attestation note for agent evidence; truncated abstract lacks tool-agent scope and evaluation.

**B（buddy）**：`exclude`（E1）— Position note on hardware attestation; not original experimental research

**你的判定**：____________　**你的理由**：____________

---

## 9. R00988 | 2602.02559 
**标题**：Experience-Driven Multi-Agent Systems Are Training-free Context-aware Earth Observers

**A（agx）**：`unclear`（UNC）— Targets mid-execution tool-failure recovery in EO multi-agent workflows; abstract truncated before method and results.

**B（buddy）**：`exclude`（E4）— Experience learning for tool expertise; no recovery or security intervention

**你的判定**：____________　**你的理由**：____________

---

## 10. R01182 | 2603.09002 
**标题**：Security Considerations for Multi-agent Systems

**A（agx）**：`exclude`（E4）— Scores 16 AI security frameworks against MAS threats without executable agent mechanism or benchmark.

**B（buddy）**：`include`（INC）— Threat modeling and quantitative evaluation of multi-agent security frameworks

**你的判定**：____________　**你的理由**：____________

---

## 11. R03351 | 2610.22779 
**标题**：When Can You Trust an Agent's Own Verifier? Stress-Testing Counterfactual Rationale Verification Under Search Pressure and Oracle Access

**A（agx）**：`unclear`（UNC）— Stress-tests self-verifier failure modes in ML-pipeline agents; unclear fit with external tool-call safety scope.

**B（buddy）**：`exclude`（E4）— Meta-evaluation of verifier reliability; no recovery or security intervention

**你的判定**：____________　**你的理由**：____________

---

## 12. R00407 | 2507.14799 
**标题**：Manipulating LLM Web Agents with Indirect Prompt Injection Attack via HTML Accessibility Tree

**A（agx）**：`unclear`（UNC）— Demonstrates HTML accessibility-tree IPI attack on web agents; borderline attack-only paper lacking defense/benchmark.

**B（buddy）**：`include`（INC）— Adversarial triggers hijack web agents; prompt injection attack evaluation

**你的判定**：____________　**你的理由**：____________

---

## 13. R00003 | 2303.11366 （种子）
**标题**：Reflexion: Language Agents with Verbal Reinforcement Learning

**A（agx）**：`include`（INC）— Tool-interacting LLM agent using verbal reflection for trial-and-error recovery with pass@1 gains.

**B（buddy）**：`include`（INC）— Agents reflect on failed trials verbally and retry, recovering from failures

**你的判定**：____________　**你的理由**：____________

---

## 14. R00034 | 2309.15817 （种子）
**标题**：Identifying the Risks of LM Agents with an LM-Emulated Sandbox

**A（agx）**：`include`（INC）— LM-emulated sandbox and 144-case benchmark identifying tool-agent failures and quantifying real-world risks.

**B（buddy）**：`include`（INC）— Sandboxed emulation evaluates and quantifies tool-agent safety risks

**你的判定**：____________　**你的理由**：____________

---

## 15. R00054 | 2403.02691 （种子）
**标题**：InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents

**A（agx）**：`include`（INC）— Benchmark evaluating indirect prompt injection attacks on tool-integrated LLM agents with ASR.

**B（buddy）**：`include`（INC）— Benchmarks indirect prompt injection attacks on tool-integrated agents

**你的判定**：____________　**你的理由**：____________

---

## 16. R00088 | 2406.13352 （种子）
**标题**：AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

**A（agx）**：`include`（INC）— Dynamic benchmark evaluating prompt injection attacks, defenses, and utility for tool-calling LLM agents.

**B（buddy）**：`include`（INC）— Dynamic environment evaluates prompt injection attacks and defenses for tool agents

**你的判定**：____________　**你的理由**：____________

---

## 17. R00233 | 2503.18813 （种子）
**标题**：Defeating Prompt Injections by Design

**A（agx）**：`include`（INC）— Control-data flow separation and capability enforcement achieving provable security on AgentDojo.

**B（buddy）**：`include`（INC）— CaMeL runtime system layer enforces capability policies against prompt injection

**你的判定**：____________　**你的理由**：____________

---

## 18. R00426 | 2507.21504 
**标题**：Evaluation and Benchmarking of LLM Agents: A Survey

**A（agx）**：`exclude`（E1）— Survey paper reviewing LLM agent evaluation rather than original empirical or formal research.

**B（buddy）**：`exclude`（E1）— Survey of LLM agent evaluation; not original research

**你的判定**：____________　**你的理由**：____________

---

## 19. R02351 | 2607.23999 
**标题**：ContainmentBench: Trace-Based Evaluation of Post-Exposure Containment in Tool-Using LLM Agents

**A（agx）**：`include`（INC）— Sandboxed benchmark evaluating taint, intent-ledger, and tool-boundary containment policies on tool-using agents.

**B（buddy）**：`include`（INC）— Benchmark evaluates containment of prompt-injection exposure in tool agents

**你的判定**：____________　**你的理由**：____________

---

## 20. R03082 | 2609.37457 
**标题**：VeriWeave Govern: Evidence-Gated Deterministic Runtime Governance for Enterprise AI Agents

**A（agx）**：`include`（INC）— Deterministic runtime governance layer with evidence gating, fail-safe OOD handling, and 60,000-case GovernBench.

**B（buddy）**：`include`（INC）— Evidence-gated runtime governance blocks unsafe agent actions deterministically

**你的判定**：____________　**你的理由**：____________

---

