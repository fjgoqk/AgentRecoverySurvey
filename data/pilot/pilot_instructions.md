# Pilot 人工金标准标注说明（P4，需用户完成）

## 目的
完成 40 条 Pilot 标注（5 篇种子 + 35 条分层抽样），用于：
1. 校准双 AI 评审 A/B 对 PICO 与排除码的理解；
2. 计算预筛一致度（Cohen's κ / PABAK）；
3. 通过 Pilot 后才允许启动全量双盲初筛（sr-screener Phase 2 门禁）。

## 文件
- `pilot_labels_template.csv`：40 行，列：record_id, arxiv_id, title, abstract, is_seed, decision, code, reason, notes
- 判定填写：`decision` ∈ {include, exclude, unclear}；`code` ∈ {INC, UNC, E1…E9}；`reason` ≤15 词英文。

## 判定口径（对齐协议 §C.1–C.2）
- 纳入：工具调用型 LLM agent × 恢复/故障安全机制（执行隔离、运行时验证、失败后恢复/回退、攻击与评测基准）× 有实证/基准/形式化结果。
- 排除码按序：E1 非原创研究 → E2 时间/语言 → E3 非工具调用 agent → E4 无恢复/安全干预 → E5（仅全文）无实质 → E6 无相关结局 → E7 越界/私有 → E8（仅全文）不可获取 → E9 其他。
- 初筛阶段不得用 E5/E8 排除；不确定判 `unclear (UNC)`。

## 5 篇种子（必须判 include）
CaMeL `2503.18813`、Reflexion `2303.11366`、AgentDojo `2406.13352`、ToolEmu `2309.15817`、InjecAgent `2403.02691`。

## 完成后
把填好的 CSV 放回本目录（命名 `pilot_labels_filled.csv`），并告知会话；随后由 DSH 运行一致度统计并进入 Phase 3。
