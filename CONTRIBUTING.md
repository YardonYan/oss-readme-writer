# 贡献指南

这个仓库的产物是给 AI Agent 用的规则，改动有三条硬要求：**块库一致、中英平行、自检通过**。不满足的 PR 会卡在 `check_readme.py` 上。

## 一、改内容

| 想改什么 | 改哪里 | 别动什么 |
| --- | --- | --- |
| 某一节的写法 | `blocks/<类型>/<块>.md` 的骨架与写法要点 | 块头注释里的 `block: id` 与分组 |
| 装配顺序、块归属、触发条件 | `blocks/manifest.json` | 不要只改脚本不改清单 |
| 章节细则与口径 | `references/` 下对应文件 | 不要在同一处改两遍造成两个版本 |
| 图示与插画规则 | `assets/` | 不要引入外部字体、渐变背景、装饰性插画 |

## 二、新增块的三步

1. 在 `blocks/manifest.json` 的 `files` 登记路径，并在 `head` / `tail` / 某个 `types` 的 `blocks` 里挂上；附加块则写进 `addons`（带 `slot`：head / early / body / tail）与 `files`；要可关就再加进该类型的 `optional`。
2. 写块文件，四段结构：块头注释 → `<!-- lang:zh -->` 段 → `<!-- lang:en -->` 段。两种语言的标题层级必须一一对应。
3. 跑检查：

```bash
python scripts/check_readme.py --all .
```

它会拦下：登记与文件不一致、中英段缺失或颠倒、占位符括号不成对、块头 id 写错、`optional` 里的块不在 `blocks` 里。

## 三、改 README 与示例

- 中英两版同步改，`--peer` 会比对标题层级、图数、表数是否平行。
- `examples/` 下的成品示例同样要过自检；示例改了就把对应版本号与 `CHANGELOG.md` 一起更新。
- 版本号按语义化版本走：加块、加脚本、改规则算 minor；只修措辞算 patch。

## 四、提交前

- 全量跑 `python scripts/check_readme.py --all .`，必须 `RESULT: PASS`。
- 在 `CHANGELOG.md` 记一条，只记对外可见的变化。
- 提交信息用 `feat:` / `fix:` / `docs:` / `ci:` 前缀，一句话说清改了什么。

可选：装一次本地钩子，push 前自动跑自检。

```bash
git config core.hooksPath .githooks
```

## 五、不接受的改动

- 只改中文、不同步英文。
- 直接把骨架当成品提交（残留 `{{ }}` 占位符或块边界标记）。
- 往 `assets/` 塞外部图片、字体或未标明来源的素材。
- 编造 star 数、用户量、效果截图。
