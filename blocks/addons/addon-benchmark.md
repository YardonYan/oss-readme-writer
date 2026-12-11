<!-- block: addon-benchmark | 组: addons | 位置: body | 条件附加 -->
<!-- 触发条件：README 里讲了速度、准确率、成本上的优势，且作者能自己跑出数字。
     写法要点：三件套——测什么、怎么测、测在哪；必须给对照组与复现命令；主动写一项劣势。
     没跑过就不写这块，改成一行为什么现在没有数据。 -->

<!-- lang:zh -->
## 性能与复现

**测什么**：{{任务与数据规模，例：1,000 条 128 token 的请求}}
**怎么测**：`{{scripts/bench.py}}`，对照组 {{对照项目 + 版本}}
**测在哪**：{{CPU/GPU 型号}} · {{内存}} · {{系统}} · {{运行时版本}}

| 指标 | 本仓库 | 对照 | 条件 |
| --- | --- | --- | --- |
| {{吞吐}} | {{1,240 req/s}} | {{810 req/s}} | {{单卡 A10，batch=8}} |
| {{P95 延迟}} | {{210 ms}} | {{340 ms}} | {{同上}} |

**劣势**：{{一项本仓库更慢或更贵的指标}}。数字随机器变化，以你自己跑出来的为准。

```bash
{{复现命令}}
```
<!-- /lang:zh -->

<!-- lang:en -->
## Benchmarks

**What**: {{task and data size, e.g. 1,000 requests of 128 tokens}}
**How**: `{{scripts/bench.py}}`, compared against {{baseline + version}}
**Where**: {{CPU/GPU}} · {{RAM}} · {{OS}} · {{runtime version}}

| Metric | This repo | Baseline | Conditions |
| --- | --- | --- | --- |
| {{Throughput}} | {{1,240 req/s}} | {{810 req/s}} | {{single A10, batch=8}} |
| {{P95 latency}} | {{210 ms}} | {{340 ms}} | {{same}} |

**Where it loses**: {{one metric this repo is slower or costlier on}}. Numbers move with hardware; rerun them yourself.

```bash
{{reproduce command}}
```
<!-- /lang:en -->
