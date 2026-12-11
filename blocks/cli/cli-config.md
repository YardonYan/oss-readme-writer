<!-- block: cli-config | 组: cli | 必选 -->
<!-- 写法要点：
     - 必填与可选配置分开标；密钥只写获取方式，不写实际值。
     - 目录树只列对外相关与关键内部目录，注释写用途。 -->

<!-- lang:zh -->
## 配置与结构

| 配置项 | 必填 | 说明 |
| --- | --- | --- |
| `{{NAME}}` | ✅ | {{说明}} |
| `{{NAME}}` | ❌ | {{说明}} |

```text
{{repo}}/
├── {{dir}}/        # {{用途}}
├── {{file}}        # {{用途}}
└── README.md
```
<!-- /lang:zh -->

<!-- lang:en -->
## Configuration and layout

| Setting | Required | Notes |
| --- | --- | --- |
| `{{NAME}}` | ✅ | {{notes}} |
| `{{NAME}}` | ❌ | {{notes}} |

```text
{{repo}}/
├── {{dir}}/        # {{purpose}}
├── {{file}}        # {{purpose}}
└── README.md
```
<!-- /lang:en -->
