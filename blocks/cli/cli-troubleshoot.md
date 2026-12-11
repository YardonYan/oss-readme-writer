<!-- block: cli-troubleshoot | 组: cli | 可关（默认装配，--skip cli-troubleshoot 关闭） -->
<!-- 写法要点：
     - 标题写读者会遇到的现场现象，不写「排错」「FAQ」这种结论式标题当小节名。
     - 按常见到罕见排序；每条给可复制命令，不给「请检查配置」这种空话。
     - 只收真实遇到过的问题，预防性瞎猜的问题不要写。 -->

<!-- lang:zh -->
## 常见问题排查

| 现象 | 原因 | 处置 |
| --- | --- | --- |
| `{{报错原文或现象}}` | {{原因}} | `{{命令}}` |
| {{现象}} | {{原因}} | {{处置}} |

<details>
<summary>以上都没解决时的排查顺序</summary>

1. 确认版本：`{{命令}}` — 版本过旧是多数「命令不存在」的根因。
2. 打开详细日志：`{{命令}}` — 先看第一条报错，不看最后一行。
3. 最小复现：`{{最小命令}}` — 去掉自定义参数再跑一次。
</details>
<!-- /lang:zh -->

<!-- lang:en -->
## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| `{{error text or symptom}}` | {{cause}} | `{{command}}` |
| {{symptom}} | {{cause}} | {{fix}} |

<details>
<summary>If none of the above helps</summary>

1. Check the version: `{{command}}` — an outdated build explains most "command not found" reports.
2. Turn on verbose logs: `{{command}}` — read the first error, not the last line.
3. Reduce to a minimal case: `{{minimal command}}` — drop custom flags and run again.
</details>
<!-- /lang:en -->
