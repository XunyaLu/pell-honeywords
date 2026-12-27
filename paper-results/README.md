# Aggregate results / 实验汇总数据

*Pell-based honeyword generation with system-issued passwords and probability capping*

## Quick start / 快速使用

From this directory (`paper-results`), run the following commands. The first uses only the Python standard library. The remaining commands install plotting dependencies and render Figures 3–5. Tested with Python 3.11, NumPy 2.4.6 and Matplotlib 3.11.2.

在 `paper-results` 目录中运行以下命令。第一条只需 Python 标准库。后两条安装绘图依赖并重画图 3 至图 5。已有依赖时可跳过安装。

```sh
python scripts/verify.py
python -m pip install -r requirements.txt
python scripts/plot.py
```

The manuscript PDFs are in [figures](./figures/). New plots go to `generated/`. A different font or rendering backend may affect text placement. Both scripts work with the CSV files alone. They do not retrieve external data.

[figures](./figures/) 保留投稿稿中的矢量图。新图写入 `generated/`，不会覆盖原图。字体和渲染环境可能影响排版。脚本仅读取本包的 CSV，无需下载口令。

## Manuscript map / 论文与文件对应关系

All paths below are relative to [data](./data/). All CSVs are UTF-8. Percentages range from 0 to 100. Probability fields range from 0 to 1. Counts refer to test accounts unless otherwise noted.

下表文件位于 [data](./data/) 中，采用 UTF-8 编码。百分数范围为 0 至 100，概率字段范围为 0 至 1。除另有说明外，命中数按测试账户计。

| Paper / 论文 | CSV | Contents / 内容 |
|---|---|---|
| Table 4 | [table4_pools](./data/table4_pools.csv) | Segment inventory by class / 各字符类片段池规模 |
| Table 5, §5.3 | [main_by_seed](./data/main_by_seed.csv) | Top-1 and top-2 counts by generator, model, seed and k / 各条件的前一及前二命中数 |
| Figure 3 | [Top-1](./data/fig3a_top1_percent.csv), [Top-2](./data/fig3b_top2_percent.csv) | Mean identification rates (%) / 平均识别成功率 |
| Table 7 | [identification](./data/table7_identification.csv), [extra counts](./data/table7_extra_by_seed.csv) | Feature-BEST, SKP and STP (%) and additional counts / 三种设置下的百分数及补充计数 |
| Table 8 | [false alarms](./data/table8_false_alarms.csv), [budget counts](./data/budget_by_seed.csv) | FPP (%) and counts at four budgets / 四档预算下的误报百分数与计数 |
| Figure 4 | [thresholds](./data/fig4_threshold_percent.csv), [counts](./data/threshold_by_seed.csv) | FPP and FNP (%) and counts / 阈值变化下的误报、漏报及计数 |
| Table 9 | [validation](./data/table9_validation.csv) | Cap, 100,000 accounts, percentages and false-alarm counts / 十万账户验证 |
| §§5.5, 5.7 | [summary](./data/validation_summary.csv), [by seed](./data/validation_by_seed.csv), [calibration](./data/validation_plans.csv) | Validation probabilities, counts and calibration / 验证概率、命中数和校准参数 |
| Figure 5, §5.6 | [scaling](./data/fig5a_scaling.csv), [comparison](./data/fig5b_comparison.csv), [setup](./data/setup_cost.csv) | Generation times (µs), storage (bytes), setup (ms) / 生成时间（微秒）、字段占用（字节）、初始化时间（毫秒） |

## Reading the data

1. **Design.** The paper uses nine methods, four candidate counts (4, 10, 20, 50) and five seeds (11, 23, 47, 71, 89). That gives 180 conditions. The 1,350 model rows share test sets within a condition. Do not add their account counts. CNN and LSTM were evaluated only at k = 20. Matched-List denotes the matched-distribution control, called List-Def in the original records.
2. **Identification.** Feature-BEST names the model chosen on validation data in brackets. FB1 and FB2 are its top-1 and top-2 percentages. SKP and STP use known and estimated reference distributions, respectively. For issued methods they use the user-chosen distribution as a reference. N/A indicates an unevaluated setting. The two information settings are reported separately from the eight baseline models.
3. **Budgets and thresholds.** In Table 8, dos denotes the fixed popular-password list and fpp the method-informed list. Suffixes indicate the per-account budget. Each condition contributes once. In Figure 4, the FNP curve uses the larger of two five-seed means at each threshold. The supplementary score is named per method. Zero observed events among 3,000 accounts does not imply zero risk.
4. **Independent validation.** Five new seeds (101, 211, 307, 401, 503) each supplied 20,000 Cap accounts. The summary uses the Q-observed variant. Different thresholds and budgets reuse the same accounts. FNP uses capped-probability ranking. Table 9 reports percentages at budget 1,000, including the recorded exact binomial 95% FPP intervals. The validation summary and calibration files use probabilities. The top-1,000 mass in the calibration file refers to one draw.
5. **Costs.** The scaling run and paired comparison are separate timing runs. Figure 5 converts microseconds to milliseconds. The 44.12% reduction refers to the paired run only. Storage excludes account identifiers, shared models and database overhead.
6. **Checks.** Counts are taken from archived totals or recovered by rounding the reported per-seed rate times 600 to the nearest integer. The verification script recomputes means, compares counts with the published rates and checks interval endpoints against the archived summary. It does not re-estimate confidence intervals or rerun the original experiment. SHA256SUMS.json lists file digests relative to this directory, excluding the manifest itself.

## 数据解读

1. **实验规模。** 九种方法、四种候选规模（4、10、20、50）和五个种子（11、23、47、71、89）共 180 组条件。同一条件的多个模型共用测试集，不能把 1,350 行的样本量相加。CNN 和 LSTM 只在 k = 20 下测试。原记录中的 List-Def 在当前稿中称为 Matched-List。
2. **识别结果。** Feature-BEST 方括号内标出验证集选定的模型。FB1 和 FB2 分别表示前一、前二识别成功率。SKP 与 STP 分别使用已知和估计的参考分布。颁发方案的这两项评分也以用户自选分布为参照。N/A 表示该项未评估。
3. **预算与阈值。** 表 8 的 dos 表示固定高频列表，fpp 表示方法知情列表，数字后缀为在线预算。每组条件只计一次。图 4 对每个阈值分别求两种排序器的五种子平均漏报率，再取较高者。3,000 个账户中没有观察到误报不能推出误报风险为零。
4. **独立验证。** 五个新种子（101、211、307、401、503）各产生 20,000 个 Cap 账户。汇总仅取 Q-observed 版本。不同阈值与预算复用这批账户，漏报按截顶后概率排序。表 9 为预算 1,000 下的百分数，含原记录的误报率精确二项 95% 置信区间。验证汇总与校准文件采用概率值。前 1,000 项的概率质量按单次提议计算。
5. **开销。** 图 5 的两组计时分别测量。44.12% 仅对应同一批账户的配对比较。图中将微秒换算为毫秒。单账户存储不含标识符、共享模型和数据库开销。
6. **核验边界。** 命中数来自存档计数，或由逐种子成功率乘 600 后四舍五入恢复。脚本复算均值、核对计数与百分数，并比对原始汇总中的区间端点。未重新估计置信区间或重跑完整实验。SHA256SUMS.json 使用当前目录下的相对路径，不含清单自身。

## Data scope / 数据范围

This package contains aggregate statistics and plotting code. Password strings, account-level records, model caches and keys are excluded. The data support verification of the reported summaries. The package does not reproduce corpus processing or model training.

本包仅含汇总统计、成图和核验绘图程序。排除口令、账户级数据、模型缓存及密钥。可以核验论文汇总结果，不能仅凭本包重建原始语料处理或训练流程。
