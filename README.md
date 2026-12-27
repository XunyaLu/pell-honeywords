# Pell-based honeywords · 蜜词生成与概率截顶

**Pell-based honeyword generation with system-issued passwords and probability capping**

[Download the aggregate results / 下载汇总数据包](./pell-honeywords-results.zip) · [Data / 数据](./paper-results/data/) · [Figures / 图表](./paper-results/figures/) · [Guide / 使用说明](./paper-results/README.md) · [中文](#中文说明)

## English

This repository accompanies a study of nine honeyword generators. For the current manuscript, start with **[paper-results](./paper-results/)**. It contains aggregate counts, figure and table data, the manuscript figures, and two small scripts for checking the results and redrawing Figures 3–5. The scripts run offline without a password corpus.

### What changed with capping?

With 20 candidates, both issued schemes had top-1 identification rates close to the 5% random baseline under Feature-BEST. Their false-alarm rates differed substantially. The numbers below use the same 1,000 method-informed guesses per account, with an alarm on the first honeyword hit.

| Generator / 生成方法 | Top-1 · Feature-BEST | False-positive probability / 误报概率 |
|---|---:|---:|
| Issued-PTH | 4.80% | 99.37% |
| Issued-PTH-Cap | 5.53% | 14.67% |

These are five-seed results with 600 test accounts per seed and generator. The comparison includes both support restriction and probability clipping. See [Table 7](./paper-results/data/table7_identification.csv) and [Table 8](./paper-results/data/table8_false_alarms.csv).

In a **separate validation** of Cap with 100,000 additional accounts, raising the threshold from one to three distinct hits reduced FPP from 14.572% to 0.0440% (44 false alarms). FNP under ranking by capped probability rose from 4.951% to 14.990%. See [Table 9](./paper-results/data/table9_validation.csv).

### Check the results

From the repository root or the extracted ZIP, run `python paper-results/scripts/verify.py` with Python 3.11. See the [bilingual guide](./paper-results/README.md) for plotting instructions, units and study limitations.

## 中文说明

本文比较九种蜜词生成方法。当前稿件的数据、矢量图和核验脚本集中在 **[paper-results](./paper-results/)**。下载上方压缩包后，进入解压目录运行 `python paper-results/scripts/verify.py` 即可核对主要结果。重画图 3 至图 5 的步骤见[使用说明](./paper-results/README.md)。

### 平坦性与误报风险

每个账户有 20 个候选口令时，两个颁发方案在 Feature-BEST 下的首次识别成功率都接近 5% 的随机基线。在每个账户允许 1,000 次方法知情猜测、首次命中蜜词即告警的设置下，Cap 的误报概率比原方案低 84.70 个百分点。这个结果体现了限制支撑集和概率截顶的共同影响。主实验每种方法使用五个随机种子，每个种子有 600 个测试账户。

另一次验证使用 100,000 个新增账户。将告警阈值从 1 提高到 3 后，Cap 的误报概率从 14.572% 降至 0.0440%，共观察到 44 次误报。按截顶后口令概率排序时，漏报概率从 4.951% 升至 14.990%。主实验和独立验证的统计口径见[数据说明](./paper-results/README.md)。

## Scope and versions / 范围与版本

- The current package supports checks of reported statistics and plots. It excludes password strings, account-level records, model caches and research keys. Full account generation and model training are outside its scope.
- 新数据包支持汇总结果核验及论文插图重绘。原始和清洗后的口令、账户记录、模型缓存及研究密钥均未纳入。完整的账户生成和模型训练不在本包范围内。
- The earlier `pell-honeywords-reproducibility.zip` and root-level `requirements.txt` are historical files. Use `pell-honeywords-results.zip` and `paper-results/requirements.txt` for the current manuscript.
- 旧版压缩包及根目录的依赖文件保留作历史记录。请按当前稿件的表号使用新版数据包，避免混用不同版本的图表。根目录的 [SHA256SUMS.json](./SHA256SUMS.json) 列出新版压缩包和本次发布文件的校验值。
