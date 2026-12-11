<!-- block: addon-security | 组: addons | 位置: body（靠后，接入前必看）| 条件附加 -->
<!-- 触发条件：处理用户数据、需要写权限或联网、分发安装包需要签名、有插件生态。
     写法要点：披露渠道 + 可兑现的时限；数据外发写清开关名与默认值；有签名就给指纹或公钥。
     只写已经做到的承诺，不写「绝对安全」「银行级加密」这类无法验证的话。 -->

<!-- lang:zh -->
## 安全与数据

| 事项 | 说明 |
| --- | --- |
| 报告漏洞 | {{security@example.com}}，或 {{私密 advisory 链接}}；{{3}} 个工作日内首次回复 |
| 数据处理 | {{默认全程本地处理，不上传}}；{{遥测默认关闭，可用 `{{TELEMETRY=0}}` 关闭}} |
| 联网行为 | {{仅在 {{--sync}} 时访问 {{域名}}，其余操作不出网}} |
| 安装包校验 | {{GPG / 公钥}} · `{{校验命令}}` 应输出 `{{指纹}}` |

已知限制：{{例如插件运行在同一进程内，不提供沙箱隔离}}。
<!-- /lang:zh -->

<!-- lang:en -->
## Security and data

| Topic | Detail |
| --- | --- |
| Report a vulnerability | {{security@example.com}} or {{private advisory link}}; first reply within {{3}} business days |
| Data handling | {{Processed locally, never uploaded}}; {{telemetry off by default, disable with `{{TELEMETRY=0}}`}} |
| Network access | {{Only {{domain}} when {{--sync}} is used}} |
| Verify installers | {{GPG / public key}} · `{{verify command}}` should print `{{fingerprint}}` |

Known limits: {{e.g. plugins run in-process, no sandbox isolation}}.
<!-- /lang:en -->
