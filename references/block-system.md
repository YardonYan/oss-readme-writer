# 块体系与装配规则

一份模板套所有项目会写偏：技能包读者要触发场景，CLI 读者要一条命令跑通，系统读者要分步启动。所以本技能把 README 拆成**块**：公共块管所有仓库都一样的骨架，类型块管四类项目的差异，附加块按条件加，条件块达标才装。

## 一、四类块

| 类别 | 数量 | 作用 | 例子 |
| --- | --- | --- | --- |
| 公共块 | 6 | 每个仓库都要的头尾骨架 | `header` `toc` `what` `acknowledgements` `license` `footer` |
| 类型块 | 5–6 / 类 | 四类项目各自的正文骨架 | `skill-install` `cli-quickstart` `app-start` `docs-index` |
| 附加块 | 4 | 仓库满足条件才加 | `addon-ci` `addon-faq` `addon-changelog` `addon-contributing` |
| 条件块 | 1 | 达标才装，不达标整块省略 | `star-record` |

共 33 个块：6 公共 + 22 类型（skill 5 / cli 6 / app 6 / docs 5）+ 4 附加 + 1 条件。

CLI 类型单独拆了 `cli-troubleshoot` 排错块：报错原文、原因、处置三列表，加一个折叠的排查顺序。这块是**可关块**，默认装配，用 `--skip cli-troubleshoot` 关掉；仓库还没有真实遇到过的问题就关掉，不编问题凑数。

### 可关块

除了「装不装由条件决定」的附加块和条件块，类型块里还有一种**可关块**：默认装机，仓库确实不需要时手动关。

- 在 manifest 的类型里登记 `optional` 列表，块文件头注释标「可关（默认装配）」。
- 脚本参数 `--skip <块 id>`，多个用逗号分隔；关了会在标准错误里留一行记录，目录同步少掉这一节。
- 必选块不能关，关错会直接报错并列出本类型可关的块，不静默忽略。
- 目前只有 `cli-troubleshoot` 一个可关块。判断口径：**这一类仓库不一定有、但有了明显加分的块才设可关**；每个仓库都必须有的（安装、Quick Start）保持必选，不要给读者留坑。

块清单、装配顺序、适用条件都在 `blocks/manifest.json`，改装配行为只改这个文件。

## 二、装配顺序

```text
head（header → 头部附加块 → toc → what）
  → 类型块（按类型取一组）
  → body 附加块
  → 条件块
  → tail 附加块
  → tail（acknowledgements → license → footer）
```

头部附加块（徽章类）紧跟 `header`，不排到正文后面。`docs` 类型已内置贡献块，manifest 里给 `contributing` 标了 `skip_for`，脚本会自动跳过，不重复。

## 三、块文件格式

每个块一个文件，四段结构：

```markdown
<!-- block: 块 id | 组 | 位置 | 必选或条件 -->
<!-- 写法要点：给 Agent 看的规则，装配时默认不输出（--keep-notes 可保留） -->

<!-- lang:zh -->
中文骨架，占位符写成 {{中文占位}}
<!-- /lang:zh -->

<!-- lang:en -->
English skeleton, placeholders as {{PLACEHOLDER}}
<!-- /lang:en -->
```

约定：

- 两种语言写在同一个文件里，结构必须平行——这是中英两版 README 不走样的保证。
- 占位符统一用 `{{ }}`，交付前必须全部替换；自检脚本会把残留的 `{{` 当成问题报出来。
- 写法要点写在注释里，不进成品 README。
- 块只写骨架和写法提示，不写具体项目内容。

## 四、装配脚本

```bash
# 看有哪些块
python scripts/assemble_readme.py --list

# 按类型拼骨架（中文默认）
python scripts/assemble_readme.py --type skill

# 英文版 + 附加块
python scripts/assemble_readme.py --type cli --lang en --addons ci,faq

# 仓库还没有真实排错场景，关掉排错块
python scripts/assemble_readme.py --type cli --skip cli-troubleshoot

# 达标仓库加 Star 记录，写到文件
python scripts/assemble_readme.py --type app --star-record --out README.skeleton.md
```

脚本行为：

- 目录默认按已拼装块的二级标题自动生成，锚点按 GitHub 规则推算（转小写、去标点与 emoji、空格转连字符）；`--no-toc` 关掉自动目录。
- 默认输出块边界注释 `<!-- [block] id -->`，方便回溯每节来自哪个块；`--no-markers` 去掉。
- 跳过或未装配的块会在标准错误里说明原因，包括条件块没达标的原因。
- 零第三方依赖，Python 3.10+。

不想跑脚本时，直接读 `blocks/` 下对应文件手工拼，效果一样。

## 五、改块的规矩

- 成品 README 不留块标记和写法注释；骨架只是起点，填充时按项目实际增删。
- 改规则改块文件和 manifest，不改已经交付的 README。
- 新增块：先在 manifest 登记 `files` 与归属（head / tail / 类型 / 附加 / 条件），再写文件；脚本会校验清单里的块都能找到文件。
- 删块：从 manifest 移除引用，文件可留着备查。

改完块库或装配脚本，跑一遍块库自检，别等功能跑到才发现：

```bash
python scripts/check_readme.py --all .
```

`--all .` 会把 README、中英平行、块库三件事一次查完；只想查块库就单用 `--blocks blocks`。

它会拦下六类破损：登记了但文件缺失、文件存在但未登记、中英段缺失或顺序颠倒、占位符括号不成对、块头 id 与登记不一致、`optional` 里的块不在本类型 `blocks` 里。

## 六、和其他规范的关系

| 文件 | 管什么 |
| --- | --- |
| `references/readme-blueprint.md` | 每节写什么、怎么取舍 |
| `references/project-types.md` | 四类项目的章节侧重与误区 |
| `references/personal-style.md` | 口吻、配色、徽章、折叠等风格基线 |
| `assets/illustration-rules.md` | 配几张图、图怎么画 |
| `blocks/` + `scripts/assemble_readme.py` | 可执行骨架与拼装 |
