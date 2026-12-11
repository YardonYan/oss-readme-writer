#!/usr/bin/env python3
"""交付前自检：README 完整性、About 格式、topics 规范、块库一致性。

零第三方依赖，Python 3.10+。发布前跑一遍，拦住那些「看起来写完了、其实点开就坏」的问题。

用法：
    python check_readme.py --all ..                    # 一条命令跑完：README、双版平行、块库
    python check_readme.py --readme ../README.md --peer ../README.en.md
    python check_readme.py --about "中文描述 | English restatement"
    python check_readme.py --topics agent-skill,markdown,readme
    python check_readme.py --blocks ../blocks

README 检查项：残留占位符、块边界标记、图片引用是否存在、回到顶部锚点是否成对、
代码围栏是否闭合、目录锚点与实际标题是否对得上。
--peer 额外比对中英两版的结构是否平行（标题层级序列、图数、表数）。

退出码：全部通过为 0，存在问题为 1。
"""

import argparse
import json
import pathlib
import re
import sys

# 正则占位符：标签名以中文开头（如 <项目名>）。
# 合法 HTML 标签（img/div/summary 等）标签名是 ASCII 字母，即使 alt 属性含中文也不报错。
REGEX_PATTERNS = [
    (r"<[一-龥][^>]*>", "尖括号内中文占位符"),
]

# 纯字符串标记，直接在文本中查找，避免反斜杠转义。
LITERAL_MARKERS = [
    ("TODO", "未完成标记 TODO"),
    ("OWNER/REPO", "仓库名占位符 OWNER/REPO"),
    ("{{", "未替换的块占位符 {{ }}"),
    ("<!-- [block]", "残留的块边界标记"),
    ("...", "裸英文省略号占位"),
]

BANNED_TOPIC_WORDS = {"awesome", "best", "tool", "software", "learning", "popular"}

FENCE = "```"
LINK_TOC = re.compile(r"^\s*[-*]\s+\[(.+?)\]\(#([^)]+)\)")
LINK_IMG_MD = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
LINK_ATTR = re.compile(r'(?:src|href)="([^"]+)"')
BLOCK_HEADER = re.compile(r"<!--\s*block:\s*([^|\s]+)")
LN = chr(10)


def read_text(path: str) -> str:
    return pathlib.Path(path).read_text(encoding="utf-8")


def body_lines(text: str):
    """逐行产出代码围栏之外的内容；围栏里的 # 标题不是真标题。"""
    in_fence = False
    for line in text.split(LN):
        if line.strip().startswith(FENCE):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield line


def github_anchor(title: str, seen: dict) -> str:
    """按 GitHub 规则推算标题锚点，重复标题追加 -1、-2。"""
    chars = []
    for ch in title.lower():
        if ch.isalnum() or ch in "-_":
            chars.append(ch)
        elif ch == " ":
            chars.append("-")
    base = "".join(chars).strip("-")
    if base in seen:
        seen[base] += 1
        return base + "-" + str(seen[base])
    seen[base] = 0
    return base


def is_external(ref: str) -> bool:
    lowered = ref.lower()
    if lowered.startswith(("http://", "https://", "#", "mailto:", "data:")):
        return True
    return "://" in lowered


def strip_anchor_ref(ref: str) -> str:
    return ref.split("#", 1)[0].split("?", 1)[0]


def check_links(text: str, base_dir: pathlib.Path) -> list[str]:
    """本地相对引用必须真实存在。"""
    issues: list[str] = []
    refs = LINK_IMG_MD.findall(text) + LINK_ATTR.findall(text)
    for ref in refs:
        if is_external(ref) or not ref.strip():
            continue
        target = strip_anchor_ref(ref.strip())
        if not target:
            continue
        if not (base_dir / target).exists():
            issues.append("引用不存在: " + ref)
    return issues


def check_anchor(text: str) -> list[str]:
    """用了 #readme-top 就必须有手写空锚点。"""
    issues: list[str] = []
    if "(#readme-top)" in text and 'id="readme-top"' not in text:
        issues.append("页脚用了 #readme-top，但头部缺少 <a id=\"readme-top\"></a>")
    return issues


def check_fences(text: str) -> list[str]:
    count = sum(1 for line in text.split(LN) if line.strip().startswith(FENCE))
    if count % 2:
        return ["代码围栏未闭合（" + FENCE + " 出现 " + str(count) + " 次，应为偶数）"]
    return []


def is_separator(line: str) -> bool:
    """表格分隔行：| --- | :---: | 之类。"""
    stripped = line.strip()
    if not stripped.startswith("|"):
        return False
    cells = [cell.strip() for cell in stripped.strip("|").split("|")]
    if not cells:
        return False
    for cell in cells:
        body = cell.strip(":")
        if len(body) < 3 or set(body) != {"-"}:
            return False
    return True


def cells_of(line: str) -> int:
    return len([cell for cell in line.strip().strip("|").split("|")])


def check_style(text: str) -> list[str]:
    """把风格基线里能机械判断的几条变成检查：标题唯一、图数、徽章数、代码块标语言、表格列数。"""
    issues: list[str] = []
    lines = list(body_lines(text))

    h1 = sum(1 for line in lines if line.startswith("# "))
    if h1 != 1:
        issues.append("一级标题应为 1 个，实际 " + str(h1) + " 个")

    badges = len(re.findall(r"img\.shields\.io", text))
    if badges > 5:
        issues.append("徽章过多（" + str(badges) + " 个），建议 3–4 个")

    md_images = [ref for ref in LINK_IMG_MD.findall(text) if "img.shields.io" not in ref]
    img_tags = len(re.findall(r"<img ", text))
    figures = len(md_images) + img_tags
    if figures > 6:
        issues.append("配图过多（" + str(figures) + " 张），超过上限 6 张")

    in_fence = False
    for number, line in enumerate(text.split(LN), start=1):
        stripped = line.strip()
        if not stripped.startswith(FENCE):
            continue
        if not in_fence:
            language = stripped[len(FENCE):].strip()
            if not language:
                issues.append("第 " + str(number) + " 行代码块未标注语言")
            in_fence = True
        else:
            in_fence = False

    for index in range(len(lines) - 1):
        if lines[index].strip().startswith("|") and is_separator(lines[index + 1]):
            head = cells_of(lines[index])
            sep = cells_of(lines[index + 1])
            if head != sep:
                issues.append("表格表头 " + str(head) + " 列、分隔行 " + str(sep) + " 列，对不上")

    return issues


def headings_and_anchors(text: str) -> tuple:
    """返回（标题锚点集合，二级标题列表，目录标题名）。"""
    seen: dict = {}
    anchors = []
    level2 = []
    toc_title = None
    for line in body_lines(text):
        if not line.startswith("## ") and not line.startswith("### "):
            continue
        title = line.lstrip("#").strip()
        level = 2 if line.startswith("## ") else 3
        anchors.append(github_anchor(title, seen))
        if level == 2:
            if toc_title is None and ("目录" in title or "contents" in title.lower()):
                toc_title = title
            level2.append(title)
    return set(anchors), level2, toc_title


def check_toc(text: str) -> list[str]:
    """目录里的锚点要能对上真实标题。"""
    issues: list[str] = []
    anchors, _, toc_title = headings_and_anchors(text)
    entries = []
    for line in body_lines(text):
        match = LINK_TOC.match(line)
        if match:
            entries.append((match.group(1).strip(), match.group(2).strip()))
    if not entries:
        return issues
    for title, target in entries:
        if target not in anchors:
            issues.append("目录锚点对不上标题: [" + title + "](#" + target + ")")
    listed = {title for title, _ in entries}
    for title in headings_and_anchors(text)[1]:
        if title == toc_title:
            continue
        if title not in listed:
            issues.append("二级标题没进目录: " + title)
    return issues


def check_readme(path: str) -> list[str]:
    issues: list[str] = []
    text = read_text(path)
    for pattern, label in REGEX_PATTERNS:
        for match in re.finditer(pattern, text):
            issues.append(label + ": " + match.group(0))
    for marker, label in LITERAL_MARKERS:
        if marker in text:
            issues.append(label + ": " + marker)
    base_dir = pathlib.Path(path).resolve().parent
    issues += check_links(text, base_dir)
    issues += check_anchor(text)
    issues += check_fences(text)
    issues += check_toc(text)
    issues += check_style(text)
    return issues


def structure_of(path: str) -> dict:
    text = read_text(path)
    levels = []
    for line in body_lines(text):
        if line.startswith("## "):
            levels.append("##")
        elif line.startswith("### "):
            levels.append("###")
    return {
        "levels": levels,
        "images": len(LINK_IMG_MD.findall(text)) + len(re.findall(r"<img ", text)),
        "tables": sum(1 for line in body_lines(text) if line.startswith("| ---")),
    }


def check_peer(first: str, second: str) -> list[str]:
    """中英两版结构应当平行：标题层级序列、图数、表数一致。"""
    issues: list[str] = []
    left = structure_of(first)
    right = structure_of(second)
    if left["levels"] != right["levels"]:
        issues.append(
            "两版标题层级不一致（" + pathlib.Path(first).name + " " + str(len(left["levels"]))
            + " 个 / " + pathlib.Path(second).name + " " + str(len(right["levels"])) + " 个）"
        )
    if left["images"] != right["images"]:
        issues.append("两版图数不一致：" + str(left["images"]) + " vs " + str(right["images"]))
    if left["tables"] != right["tables"]:
        issues.append("两版表数不一致：" + str(left["tables"]) + " vs " + str(right["tables"]))
    return issues


def check_about(text: str) -> list[str]:
    """校验 About：双语分隔、两段非空、长度可控。"""
    issues: list[str] = []
    if "|" not in text:
        issues.append("缺少中英文分隔符 '|'")
        return issues
    zh, en = (part.strip() for part in text.split("|", 1))
    if not zh:
        issues.append("中文段为空")
    if not en:
        issues.append("英文段为空")
    if len(text) > 350:
        issues.append("About 过长（" + str(len(text)) + " 字符，建议不超过 350）")
    return issues


def check_topics(csv: str) -> list[str]:
    """校验 topics：kebab-case、不含禁用泛词。"""
    issues: list[str] = []
    for topic in (t.strip() for t in csv.split(",") if t.strip()):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", topic):
            issues.append("非 kebab-case: " + topic)
        if topic in BANNED_TOPIC_WORDS:
            issues.append("禁用泛词: " + topic)
    return issues


def check_blocks(blocks_dir: str) -> list[str]:
    """块库一致性：登记与文件双向对齐、双语段齐全、占位符成对、块头 id 对得上。"""
    issues: list[str] = []
    root = pathlib.Path(blocks_dir)
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        return ["找不到 " + str(manifest_path)]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        return ["manifest.json 不是合法 JSON：" + str(exc)]

    files = manifest.get("files", {})
    registered = set(files.values())
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*.md")}

    for rel in sorted(registered - actual):
        issues.append("登记了但文件缺失: " + rel)
    for rel in sorted(actual - registered):
        issues.append("文件存在但未登记: " + rel)

    for block_id, rel in sorted(files.items(), key=lambda item: item[1]):
        target = root / rel
        if not target.is_file():
            continue
        text = target.read_text(encoding="utf-8")
        zh_open = "<!-- lang:zh -->" in text and "<!-- /lang:zh -->" in text
        en_open = "<!-- lang:en -->" in text and "<!-- /lang:en -->" in text
        if not zh_open:
            issues.append(rel + " 缺少中文段 <!-- lang:zh -->")
        if not en_open:
            issues.append(rel + " 缺少英文段 <!-- lang:en -->")
        if zh_open and en_open and text.index("<!-- lang:zh -->") > text.index("<!-- lang:en -->"):
            issues.append(rel + " 中文段应排在英文段之前")
        if text.count("{{") != text.count("}}"):
            issues.append(rel + " 占位符括号不成对（{{ " + str(text.count("{{")) + " 个 / }} " + str(text.count("}}")) + " 个）")
        match = BLOCK_HEADER.search(text)
        if not match:
            issues.append(rel + " 缺少块头注释 <!-- block: id ... -->")
        elif match.group(1) != block_id:
            issues.append(rel + " 块头 id 与登记不一致：" + match.group(1) + " ≠ " + block_id)

    for slot in ("head", "tail"):
        for block_id in manifest.get(slot, []):
            if block_id not in files:
                issues.append(slot + " 里的块未登记文件: " + block_id)

    for type_key, cfg in manifest.get("types", {}).items():
        ids = cfg.get("blocks", [])
        for block_id in ids:
            if block_id not in files:
                issues.append(type_key + " 类型块未登记文件: " + block_id)
        for block_id in cfg.get("optional", []):
            if block_id not in ids:
                issues.append(type_key + " 的 optional 不在 blocks 里: " + block_id)

    for block_id in manifest.get("conditional", {}):
        if block_id not in files:
            issues.append("条件块未登记文件: " + block_id)

    return issues


def report(title: str, issues: list[str], ok_message: str) -> int:
    if issues:
        print("[FAIL] " + title + "（" + str(len(issues)) + " 项）：")
        for item in issues:
            print("  -", item)
        return len(issues)
    print("[PASS] " + ok_message)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="README / About / topics / 块库交付前自检")
    parser.add_argument("--readme", help="README 文件路径")
    parser.add_argument("--peer", help="另一语言版本的 README，用来比对结构是否平行")
    parser.add_argument("--about", help="About 描述文本")
    parser.add_argument("--topics", help="逗号分隔的 topics 列表")
    parser.add_argument("--blocks", help="块库目录（含 manifest.json）")
    parser.add_argument("--all", dest="all_root", help="仓库根目录：自动找 README、英文版、blocks/ 一次查完")
    args = parser.parse_args()

    failures = 0

    if args.all_root:
        root = pathlib.Path(args.all_root)
        readme = root / "README.md"
        peer = root / "README.en.md"
        blocks_dir = root / "blocks"
        if readme.is_file():
            failures += report("README 检查不通过", check_readme(str(readme)), "README 结构检查通过")
            if peer.is_file():
                failures += report("两版结构不平行", check_peer(str(readme), str(peer)), "中英两版结构平行")
            else:
                print("[SKIP] 没找到 " + str(peer) + "，跳过双版比对")
        else:
            print("[SKIP] 没找到 " + str(readme))
        if (blocks_dir / "manifest.json").is_file():
            failures += report("块库检查不通过", check_blocks(str(blocks_dir)), "块库一致")
        else:
            print("[SKIP] 没找到 " + str(blocks_dir / "manifest.json") + "，跳过块库检查")
    elif args.readme:
        failures += report("README 检查不通过", check_readme(args.readme), "README 结构检查通过")
    if args.peer:
        if not args.readme:
            print("[FAIL] --peer 需要和 --readme 一起用")
            failures += 1
        else:
            failures += report("两版结构不平行", check_peer(args.readme, args.peer), "中英两版结构平行")
    if args.about:
        failures += report("About 不通过", check_about(args.about), "About 格式通过")
    if args.topics:
        failures += report("topics 不通过", check_topics(args.topics), "topics 格式通过")
    if args.blocks:
        failures += report("块库检查不通过", check_blocks(args.blocks), "块库一致")

    if failures:
        print(LN + "RESULT: FAIL (" + str(failures) + ")")
        sys.exit(1)

    print(LN + "RESULT: PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
