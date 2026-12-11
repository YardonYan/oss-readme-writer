<!-- block: addon-anti-features | 组: addons | 位置: body（末尾，紧接边界说明）| 条件附加 -->
<!-- 触发条件：容易被误用（被当成另一类东西）、或反复收到同一类需求并已明确拒绝。
     写法要点：表三列——不做、为什么、替代；每条能指向一个 issue 或文档。
     这是边界声明，不是缺点清单；语气平，不辩解。 -->

<!-- lang:zh -->
## 明确不做

| 不做 | 为什么 | 替代 |
| --- | --- | --- |
| {{托管服务}} | {{只做本地运行，数据不出机器}} | {{参考部署文档自建}} |
| {{图形界面}} | {{维护成本高于收益}} | {{CLI + {{插件}} 已覆盖主流程}} |

{{如果上面正是你要的功能}}，说明这个仓库不适合你的场景，可以看 {{更合适的项目}}。
<!-- /lang:zh -->

<!-- lang:en -->
## What this is not

| Not doing | Why | Instead |
| --- | --- | --- |
| {{Hosted service}} | {{Local-only by design; data never leaves the machine}} | {{Self-host with the deploy guide}} |
| {{GUI}} | {{Upkeep outweighs the benefit}} | {{CLI + {{plugin}} covers the main flow}} |

If one of those is what you need, this repo is the wrong tool — see {{a better fit}}.
<!-- /lang:en -->
