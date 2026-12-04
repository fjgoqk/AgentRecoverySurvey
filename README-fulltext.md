# P4 全文筛流水线

这组脚本处理第三轮标题摘要筛选后保留的 147 篇候选。它只准备全文和 AI 筛选输入，不执行 AI 筛选。

## 环境要求

- Python 3.9 或更高版本，仅使用标准库。
- Poppler 的 `pdftotext`。macOS 可用 `brew install poppler` 安装。
- 下载阶段需要访问 `https://arxiv.org`。

脚本默认从仓库根目录执行。候选顺序按 `data/screening3/labels/batch_*.json` 的文件名排序，并保留每个标签文件中的原始顺序。只选取 `decision` 为 `include` 或 `unclear` 的条目，再用 `record_id` 从 `data/identification/identification.json` 回填题名和摘要。

## 用法

先下载全部 arXiv PDF：

```bash
python3 scripts/fulltext_fetch.py
```

下载器默认每次 HTTP 请求至少间隔 3 秒，单篇最多尝试 3 次，并跳过已经存在且非空的 PDF。PDF 保存在 `data/fulltext/pdfs/`。没有 arXiv ID 的条目写入 `data/fulltext/unresolved.txt`，下载失败写入 `data/fulltext/fetch_failures.txt`。

提取全文节选：

```bash
python3 scripts/fulltext_extract.py
```

提取器调用 `pdftotext -layout`，规范换行后保留前 12000 个字符，并在末尾追加参考文献段检测标记。结果写入 `data/fulltext/<arxiv_id>.txt`。旧式 arXiv ID 中的 `/` 会在文件名中替换为 `__`，例如 `cs/9901001` 对应 `cs__9901001.txt`。

生成全文筛批次：

```bash
python3 scripts/fulltext_batch.py
```

脚本固定按每批 5 篇生成 `data/fulltext_batches/batch_NNN.json`。147 篇会得到 30 批，最后一批 2 篇。即使部分全文尚未下载，全部候选仍会进入批次，便于稳定恢复和核对总数。

首次验证前三篇可使用：

```bash
python3 scripts/fulltext_fetch.py --limit 3
python3 scripts/fulltext_extract.py --limit 3
python3 scripts/fulltext_batch.py
```

## 批次字段

每个批次文件是一个 JSON 数组，每条记录包含：

- `id`：P4 的 `record_id`，例如 `R02516`。
- `arxiv_id`：arXiv 标识；非 arXiv 条目为 `null`。
- `title`：题名。
- `abstract`：identification 数据中的摘要。
- `text_excerpt`：全文前 12000 字符及参考文献段标记。全文缺失时为 `null`。
- `fulltext_status`：`available` 或 `missing`。
- `screening_decision`：第三轮的 `include` 或 `unclear`，供追溯使用。

参考文献标记有两种形式：`[REFERENCES_SECTION_DETECTED at character N]` 表示在完整提取文本的第 N 个字符附近找到参考文献标题；`[REFERENCES_SECTION_NOT_DETECTED]` 表示没有找到常见标题。标记只用于提示，不改变前 12000 字符的截取范围。

## 中断恢复与异常处理

下载和提取都可重复运行。下载器跳过已有 PDF，提取器跳过已有非空 TXT，因此中断后直接重跑相同命令即可。需要重新提取时使用 `python3 scripts/fulltext_extract.py --force`。批次脚本每次按当前 TXT 状态重写 30 个批次；补齐新全文后应再次运行它，使相应记录从 `missing` 更新为 `available`。

若 arXiv 暂时不可达，下载器按限速规则重试并以非零状态退出，错误保存在 `fetch_failures.txt`。修复网络后重跑即可。非 arXiv 条目不会交给下载器，其信息保存在 `unresolved.txt`，后续需人工补充 PDF 到 `data/fulltext/pdfs/`，文件名应与对应 arXiv ID 的安全文件名规则一致；没有 arXiv ID 时，可在补充元数据后重新运行流水线。

可调整的常用参数包括 `--delay`、`--retries`、`--timeout`、`--limit`、`--max-chars` 和 `--batch-size`。运行 `python3 scripts/<脚本名> --help` 可查看各脚本支持的参数。
