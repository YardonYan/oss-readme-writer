<!-- block: addon-ci | 组: addons | 位置: head（接在 header 之后）| 条件附加 -->
<!-- 触发条件：仓库配了 CI 或构建流水线。
     写法要点：只挂能真实反映状态的流水线徽章；不挂长期飘红的徽章。 -->

<!-- lang:zh -->
<!-- CI 徽章：接在头部徽章行末尾，链接指向流水线页面 -->
[![CI]({{徽章地址}})]({{流水线地址}})
<!-- /lang:zh -->

<!-- lang:en -->
<!-- CI badge: appended to the header badge row, linking to the pipeline page -->
[![CI]({{badge url}})]({{pipeline url}})
<!-- /lang:en -->
