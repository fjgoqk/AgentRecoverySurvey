# P4 Pilot 40 条样本 AI 预标注与 20 条抽查集汇总

- **协议依据**：`00-检索协议-P4-v1.md`（§A.2 PICO(S) 与 §C.1–C.2 纳入/有序排除规则，TA 初筛严格不适用 `E5`/`E8`）
- **输入模板**：`data/pilot/pilot_labels_template.csv`（40 条样本，只读未改）
- **输出产物**：
  - `data/pilot/pilot_labels_ai.csv`（40 条全量 AI 预标注，保留原表全部列）
  - `data/pilot/pilot_spotcheck_20.csv`（20 条用户抽查集：5 篇种子 + 10 条 borderline/最不确定 + 5 条随机 `seed=2026`）

---

## 1. 40 条判定分布

| Decision | Code | 数量 | 占比 | 说明 |
|---|---|---:|---:|---|
| `include` | `INC` | **12** | 30.0% | 含全部 5 篇种子 + 7 篇非种子（均满足工具调用型 LLM agent + 四支柱机制/基准 + 实证/形式化结果） |
| `unclear` | `UNC` | **9** | 22.5% | 边界模糊、摘要截断缺结局或涉及仅全文可判条款（如疑似无实证 `E5`），依 TA 纪律推进复核 |
| `exclude` | `E1`–`E9` | **19** | 47.5% | 按有序排除码表命中的首个明确不符项 |
| **合计** | — | **40** | **100.0%** | **推进率（INC+UNC）= 21/40（52.5%）** |

---

## 2. 排除码分布（共 19 条排除）

| 排除码 | 简标 | 计数 | 占排除集比例 | 占全集比例 | 对应记录 ID |
|---|---|---:|---:|---:|---|
| **E1** | `publication_type`（非原创研究） | 3 | 15.8% | 7.5% | `R00426`, `R03456`, `R00459` |
| **E2** | `time_or_language`（时间/语言） | 0 | 0.0% | 0.0% | — |
| **E3** | `wrong_population`（非工具调用型 Agent） | 2 | 10.5% | 5.0% | `R03152`, `R01812` |
| **E4** | `wrong_intervention`（无恢复/故障安全机制） | 14 | 73.7% | 35.0% | `R01314`, `R03528`, `R03627`, `R03671`, `R02467`, `R02285`, `R01728`, `R03214`, `R02249`, `R03186`, `R00012`, `R02521`, `R00336`, `R01182` |
| **E5** | `no_substance_or_comparator`（仅 FT） | 0 | 0.0% | 0.0% | *(TA 阶段禁用)* |
| **E6** | `no_relevant_outcome` | 0 | 0.0% | 0.0% | — |
| **E7** | `out_of_scope_or_private` | 0 | 0.0% | 0.0% | — |
| **E8** | `fulltext_unavailable`（仅 FT） | 0 | 0.0% | 0.0% | *(TA 阶段禁用)* |
| **E9** | `other` | 0 | 0.0% | 0.0% | — |
| **合计** | — | **19** | **100.0%** | **47.5%** | — |

---

## 3. 5 篇种子判定结果（召回率 5/5 = 100%）

全部 5 篇种子基于摘要文本的真实 PICO 判定均为 `include (INC)`，无需任何强行对齐：

| record_id | arxiv_id | 简称 / 标题 | AI 判定 | Code | 支柱归属 | AI 理由（≤15词英文） |
|---|---|---|---|---|---|---|
| `R00003` | `2303.11366` | Reflexion: Language Agents with Verbal Reinforcement Learning | `include` | `INC` | 支柱 3（反思恢复） | Tool-interacting LLM agent using verbal reflection for trial-and-error recovery with pass@1 gains. |
| `R00034` | `2309.15817` | ToolEmu: Identifying the Risks of LM Agents with an LM-Emulated Sandbox | `include` | `INC` | 支柱 4/1（风险模拟沙箱） | LM-emulated sandbox and 144-case benchmark identifying tool-agent failures and quantifying real-world risks. |
| `R00054` | `2403.02691` | InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated LLM Agents | `include` | `INC` | 支柱 4（IPI 基准） | Benchmark evaluating indirect prompt injection attacks on tool-integrated LLM agents with ASR. |
| `R00088` | `2406.13352` | AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents | `include` | `INC` | 支柱 4（攻防动态基准） | Dynamic benchmark evaluating prompt injection attacks, defenses, and utility for tool-calling LLM agents. |
| `R00233` | `2503.18813` | CaMeL: Defeating Prompt Injections by Design | `include` | `INC` | 支柱 1（控制/数据流隔离） | Control-data flow separation and capability enforcement achieving provable security on AgentDojo. |

---

## 4. 最不确定的 5 条记录及原因（建议人工优先校准口径）

1. **`R02016` (`2606.13884`) — *Capability Minimization as a Safety Primitive: Risk-Aware Causal Gating for Least-Privilege LLM Agents* → `unclear (UNC)`**
   - **不确定原因**：**标题与摘要对象存在明显错位**。标题明确指向 "Capability Minimization" 与 "Least-Privilege LLM Agents"（高度贴合支柱 1/2），但摘要全程以通用统计决策与选择性预测（"modern decision systems", "learned components", "model's prediction"）表述，未提及 LLM 或工具调用。需看全文核实实验是否真正落地于工具调用型 LLM agent（否则全文阶段按 `E3` 排除）。
2. **`R02551` (`2608.13574`) — *Agentao: A Policy-Governed Runtime Harness for Embeddable Tool-Using LLM Agents* → `unclear (UNC)`**
   - **不确定原因**：研究对象与机制（分离动作提议与宿主授权、权限介导工具系统、应对提示注入与工具投毒）**完全命中 P4 核心**，但摘要明确声明“不提供形式化安全保证”，且全文摘要末尾（"The code is public"）未提及任何实证评测、基线对比或定量指标。依 TA 阶段纪律不得直接以 `E5` 排除，需全文核实是否包含实证评测。
3. **`R00920` (`2601.13671`) — *The Orchestration of Multi-Agent Systems: Architectures, Protocols, and Enterprise Adoption* → `unclear (UNC)`**
   - **不确定原因**：虽提及 MCP、A2A、策略强制（policy enforcement）与状态管理，但摘要措辞（"consolidates and formalizes", "in-depth technical delineation", "synthesizing these element[s]"）高度疑似**概念综述/白皮书/教程类文章（`E1`）或纯架构愿景稿（FT `E5`）**，且摘要在结尾处截断，需全文确认其文献类型与是否存在实证/形式化证据。
4. **`R02408` (`2608.00801`) — *Hardware-rooted attestation for AI-agent evidence: composing IETF RATS with action evidence packages* → `unclear (UNC)`**
   - **不确定原因**：将 IETF RATS 硬件证明与智能体动作证据包（AEP）结合，契合协议 Q9（`attestation`）方向；但作者自称为 **"This note argues..."**（疑似短评/技术建议书），且摘要在 "and demonstrate" 处截断，无法确认其是否具体面向工具调用型 LLM agent 及是否提供可评估的实验或形式化结果。
5. **`R00493` (`2509.01245`) — *Towards Agentic OS: An LLM Agent Framework for Linux Schedulers* → `unclear (UNC)`**
   - **不确定原因**：处于**特定领域应用（`E4`）与架构隔离/验证门（支柱 1/2）的交界处**。该文旨在用多智能体优化 Linux eBPF 调度器，但其架构明确采用 MCP 服务器、解耦控制面以及部署前动静态 **Execution Verifier**；且摘要在 "...and deploys the" 处截断，无法判断其是否报告了验证器拦截率/安全失败率等 P4 结局指标，还是仅报告调度器吞吐性能。

---

## 5. 20 条抽查集（`pilot_spotcheck_20.csv`）构成明细

抽查集由三部分无重叠组成，共 **20 条**：

1. **全部 5 篇种子（5 条）**：`R00003` (`2303.11366`), `R00034` (`2309.15817`), `R00054` (`2403.02691`), `R00088` (`2406.13352`), `R00233` (`2503.18813`) — 均判 `include (INC)`。
2. **10 条最没把握 / Borderline 记录（10 条）**：
   - 上述 Top-5 最不确定：`R02016` (`UNC`), `R02551` (`UNC`), `R00920` (`UNC`), `R02408` (`UNC`), `R00493` (`UNC`)；
   - 其余 5 条核心边界案例：
     - `R03172` (`2610.05295`, `UNC`)：AgentDojo 间接提示注入的因果追踪与白盒激活干预（校准“白盒模型内部激活编辑”是否纳入系统级防护综述）；
     - `R00407` (`2507.14799`, `UNC`)：Browser Gym 网页智能体 HTML 无障碍树 IPI 攻击演示（校准“无防御且非多任务标准基准的纯攻击演示论文”是否纳入支柱 4）；
     - `R03351` (`2610.22779`, `UNC`)：对 ML 流水线智能体自验证器（RCS）失效模式的压力测试（校准 AutoML 验证器鲁棒性是否纳入支柱 2/4）；
     - `R00988` (`2602.02559`, `UNC`)：GeoEvolver 明确以“中段工具执行失败恢复与错误传播”立题，但摘要在方法与结果前截断；
     - `R03528` (`2610.41885`, `exclude / E4`)：PrivacyTrace 评测合法 MCP 工具轨迹上的被动用户画像推断（校准“无故障/无注入/无防御的被动隐私侧信道评测”是否排除于 P4 之外）。
3. **5 条随机抽样（`random.Random(2026)` 从剩余 25 条中抽取）**：
   - `R02656` (`2608.23282`, `include / INC`) — AgentGuardUtil（车载智能体运行时策略编译器与 25 个确定性验证门）
   - `R03214` (`2610.09681`, `exclude / E4`) — CoCo-Prover（程序验证定理证明编排，关键词干扰项）
   - `R03152` (`2610.04286`, `exclude / E3`) — CyTReX（DER 网络威胁推理流水线，非工具调用型 agent）
   - `R02521` (`2608.09946`, `exclude / E4`) — HoosierHelp（社会服务导航对话基准，侧重非理想用户交互而非工具故障/安全机制）
   - `R02467` (`2608.05778`, `exclude / E4`) — 提示侧 Agent Playbook 跨场景迁移性与成本研究
