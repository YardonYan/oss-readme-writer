# About 描述与 topics 标签规范

About 是仓库名下面那行简介，也是搜索结果里最先被看到的文字。它和 README 顶部标语保持一致口径，但更短、更密。

## 一、About 描述公式

```
<中文：功能定位 + 量化卖点 + 兼容/边界> | <English: 同义复述>
```

### 中文段

按这个顺序写，缺哪项补哪项：

1. **功能定位**：项目是什么形态、给谁用、解决什么。
2. **量化卖点**：数量、规格、规则条数、模式数、语言覆盖、依赖情况。
3. **兼容 / 边界**：跑在什么环境、不覆盖什么（一句话即可）。

### 英文段

- 与中文同义概括，**不逐字翻译**；用英文仓库常见的说法（SKILL / CLI / plugin / template / workflow）。
- 只写中文段的核心信息，不补新事实。

### 长度与禁区

- 整段不超过三行；中文一句、英文一句。
- 不写口号式形容词（强大、优雅、极致）；不放链接、不堆 emoji。
- 数字必须来自真实代码或配置，不估算。

### 正反例

**差**

> 全新升级的智能设计助手，一站式打造精美界面，赋能全栈开发者，欢迎 star！

**好**

> 面向 AI Agent 的界面设计技能库：72 个技能分六类，含 5 个整合技能，附可复制话术与 HTML/TSX 模板，国内工具优先，零外部依赖。 | UI design skill pack for AI agents: 72 skills in six categories, with copy-paste prompts and HTML/TSX templates, no external dependencies.

**差（英文逐字硬译、信息空）**

> 一个用来生成博客的工具，帮助你写文章。 | A tool that generates blogs and helps you write articles.

**好**

> 按 21 条写作规则、6 种文体生成中文技术博客：选题、提纲、初稿、自审一条龙，配套前端展示站点。 | Chinese tech-blog generator: 21 writing rules, 6 styles, from outline to self-review, with a companion frontend site.

## 二、topics 标签

### 选择规则

- 全小写连字符（kebab-case）：`agent-skill`、`ui-design`；不空格、不用驼峰。
- 覆盖四类，先通用后具体：
  - **类型**：`agent-skill`、`ai-skill`、`cli`、`plugin`、`template`。
  - **兼容工具**：实际对接的工具名，如 `claude-code`、`codebuddy`、`qoder`、`fastapi`。
  - **主题领域**：`ui-design`、`markdown`、`sse`、`rag`、`workflow`。
  - **语言 / 形态**：`html`、`python`、`typescript`、`css`。
- 数量 10–20 个；宁缺毋滥，不放与项目无关的热门词蹭流量。

### 禁用泛词

`awesome`、`best`、`tool`、`software`、`learning`、`popular`——不传达任何具体信息。

### 标签核对

- 标签里的工具名、语言名要和代码实际用到的一致。
- 写完后过一遍：每个标签都能在项目里找到对应依据；找不到就删。

## 三、与 README 的一致性

- About 的功能定位 = README 标语；About 的量化卖点 = README 核心能力表的第一行。
- 英文 About 与 `README.en.md`（如有）标题口径一致；改一处时同步另一处。
