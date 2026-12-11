<!-- block: skill-install | 组: skill | 必选 -->
<!-- 写法要点：
     - 三条路径按推荐顺序：Agent 一句话安装 → 手动放进技能目录 → 不支持技能加载时的兜底。
     - 兜底路径不能省：把 SKILL.md 贴进项目规则或系统提示词。
     - 各工具技能目录给对照表，注明 SKILL.md 必须在目录根部。 -->

<!-- lang:zh -->
## 安装

### 方式一：让 Agent 自己装（推荐）

把仓库地址或技能目录指给 Agent，让它读 `SKILL.md`：

```text
{{对 Agent 说的一句话}}
```

### 方式二：手动放进技能目录

| 工具 | 技能目录 |
| --- | --- |
| {{工具}} | {{目录路径}} |

```bash
git clone {{仓库地址}} {{目标目录}}
```

### 方式三：兜底（工具不支持技能加载）

把 `SKILL.md` 全文贴进项目规则或系统提示词，效果与挂载一致。
<!-- /lang:zh -->

<!-- lang:en -->
## Install

### Option 1: let the agent install it (recommended)

Point your agent at the repo or the skill folder and ask it to read `SKILL.md`:

```text
{{the sentence you say to the agent}}
```

### Option 2: copy it into a skills directory

| Tool | Skills directory |
| --- | --- |
| {{Tool}} | {{directory path}} |

```bash
git clone {{repo url}} {{target directory}}
```

### Option 3: fallback (no skill loading)

Paste the full `SKILL.md` into your project rules or system prompt; it works the same as mounting.
<!-- /lang:en -->
