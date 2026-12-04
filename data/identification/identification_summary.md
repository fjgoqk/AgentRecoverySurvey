# P4 识别阶段汇总（2023-01-01 – 2026-11-28）

- 主检索（Q01–Q10）：4,574 条导出 → 去重后 3,802 条
- 预注册池（WorkBuddy 37 条精选）：37 条，其中 31 条与主检索重复，6 条净新增
- **合并去重后总记录：3,808 条**（identification.json）
- 去重口径：规范化 arXiv ID 优先，其次 DOI，再次（标题+第一作者+年份）
- 种子文献 5 篇均在池中
- Pilot：40 条（5 种子 + 35 分层抽样，seed=2026）

产物：
- `data/identification/identification.json`
- `data/pilot/pilot_labels_template.csv`
- `data/pilot/pilot_instructions.md`
