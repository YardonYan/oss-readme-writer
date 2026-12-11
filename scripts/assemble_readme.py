#!/usr/bin/env python3
"""按项目类型把 blocks/ 里的块拼成 README 骨架。

零第三方依赖，Python 3.10+。

用法：
    python assemble_readme.py --list
    python assemble_readme.py --type skill
    python assemble_readme.py --type cli --lang en --addons ci,faq,benchmark
    python assemble_readme.py --type cli --skip cli-troubleshoot
    python assemble_readme.py --type app --star-record --out README.skeleton.md

装配顺序：head → head 附加块 → early 附加块 → 类型块 → body 附加块 → 条件块 → tail 附加块 → tail。
目录默认按已拼装块的二级标题自动生成（--no-toc 关闭）。
块文件里 <!-- lang:zh --> 与 <!-- lang:en --> 之间是两种语言的骨架，
保证中英两版结构平行。

退出码：成功 0，参数或文件错误 1。
"""

import argparse
import json
import pathlib
import sys

NL = chr(10)


def fail(message: str) -> None:
    print("[assemble] 错误：" + message, file=sys.stderr)
    sys.exit(1)


def load_manifest(blocks_dir: pathlib.Path) -> dict:
    path = blocks_dir / "manifest.json"
    if not path.is_file():
        fail("找不到 " + str(path))
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        fail("manifest.json 不是合法 JSON：" + str(exc))
        return {}


def block_path(blocks_dir: pathlib.Path, manifest: dict, block_id: str) -> pathlib.Path:
    files = manifest.get("files", {})
    rel = files.get(block_id)
    if not rel:
        fail("manifest.files 里没有块 " + block_id)
    path = blocks_dir / rel
    if not path.is_file():
        fail("块文件缺失：" + str(path))
    return path


def extract_lang(text: str, lang: str, block_id: str) -> str:
    open_tag = "<!-- lang:" + lang + " -->"
    close_tag = "<!-- /lang:" + lang + " -->"
    if open_tag not in text or close_tag not in text:
        fail("块 " + block_id + " 缺少 " + lang + " 语言段")
    body = text.split(open_tag, 1)[1].split(close_tag, 1)[0]
    return body.strip()


def block_notes(text: str) -> str:
    head = text.split("<!-- lang:", 1)[0]
    return head.strip()


def anchor(title: str) -> str:
    """按 GitHub 规则推算标题锚点：转小写、去标点与 emoji、空格转连字符。"""
    chars = []
    for ch in title.lower():
        if ch.isalnum() or ch in "-_":
            chars.append(ch)
        elif ch == " ":
            chars.append("-")
    return "".join(chars).strip("-")


def collect_headings(parts: list) -> list:
    """收集二级标题，跳过代码围栏里的内容。"""
    titles = []
    in_fence = False
    for part in parts:
        for line in part.split(NL):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if line.startswith("## "):
                titles.append(line[3:].strip())
    return titles


def build_toc(toc_block: str, parts: list) -> str:
    heading = "## 目录"
    for line in toc_block.split(NL):
        if line.startswith("## "):
            heading = line.strip()
            break
    titles = collect_headings(parts)
    if not titles:
        return ""
    lines = [heading, ""]
    for title in titles:
        lines.append("- [" + title + "](#" + anchor(title) + ")")
    return NL.join(lines)


def plan_order(manifest: dict, args: argparse.Namespace) -> tuple:
    types = manifest.get("types", {})
    if args.type not in types:
        fail("未知类型 " + str(args.type) + "，可选：" + ", ".join(sorted(types)))
    addons = manifest.get("addons", {})
    chosen = [name.strip() for name in (args.addons or "").split(",") if name.strip()]
    for name in chosen:
        if name not in addons:
            fail("未知附加块 " + name + "，可选：" + ", ".join(sorted(addons)))

    used_addons = []
    skipped = []
    for name in chosen:
        cfg = addons[name]
        if args.type in cfg.get("skip_for", []):
            skipped.append((name, "该类型已内置同类块"))
        else:
            used_addons.append(name)

    requested_skip = [name.strip() for name in (args.skip or "").split(",") if name.strip()]
    optional = list(types[args.type].get("optional", []))
    type_blocks = list(types[args.type].get("blocks", []))
    skipped_optional = []
    for name in requested_skip:
        if name not in type_blocks:
            fail("本类型没有块 " + name + "，可用：" + ", ".join(type_blocks))
        if name not in optional:
            fail("块 " + name + " 是必选块，不能关闭；可关的只有：" + (", ".join(optional) or "无"))
        type_blocks = [block_id for block_id in type_blocks if block_id != name]
        skipped_optional.append((name, "按 --skip 关闭"))

    def addon_ids(slot: str) -> list:
        return ["addon-" + name for name in used_addons if addons[name].get("slot") == slot]

    conditional = manifest.get("conditional", {})
    conditional_ids = list(conditional) if args.star_record else []

    head = list(manifest.get("head", []))
    head_addon = addon_ids("head")
    if head and head[0] == "header":
        # 头部附加块（徽章类）紧跟 header，不排到 what 后面
        head = [head[0]] + head_addon + head[1:]
    else:
        head = head + head_addon

    order = []
    order.extend(head)
    order.extend(addon_ids("early"))
    order.extend(type_blocks)
    order.extend(addon_ids("body"))
    order.extend(conditional_ids)
    order.extend(addon_ids("tail"))
    order.extend(manifest.get("tail", []))
    return order, used_addons, skipped, conditional_ids, skipped_optional


def print_list(manifest: dict) -> None:
    files = manifest.get("files", {})
    print("块清单 v" + str(manifest.get("version", "")))
    print("")
    print("[公共块 · head]")
    for block_id in manifest.get("head", []):
        print("  " + block_id.ljust(22) + files.get(block_id, ""))
    print("")
    print("[公共块 · tail]")
    for block_id in manifest.get("tail", []):
        print("  " + block_id.ljust(22) + files.get(block_id, ""))
    print("")
    print("[类型块]")
    for type_key, cfg in manifest.get("types", {}).items():
        optional = cfg.get("optional", [])
        print("  " + type_key + " — " + cfg.get("label", ""))
        for block_id in cfg.get("blocks", []):
            tag = "  可关" if block_id in optional else ""
            print("      " + block_id.ljust(22) + files.get(block_id, "") + tag)
    print("")
    print("[附加块]")
    for name, cfg in manifest.get("addons", {}).items():
        skip = cfg.get("skip_for", [])
        skip_note = "；跳过类型：" + ", ".join(skip) if skip else ""
        print("  " + name.ljust(14) + "slot=" + cfg.get("slot", "body") + " — " + cfg.get("when", "") + skip_note)
    print("")
    print("[条件块]")
    for block_id, cfg in manifest.get("conditional", {}).items():
        print("  " + block_id.ljust(22) + cfg.get("flag", ""))
        print("      条件：" + cfg.get("condition", ""))
        print("      省略：" + cfg.get("skip_reason", ""))


def main() -> None:
    parser = argparse.ArgumentParser(description="按项目类型装配 README 骨架")
    parser.add_argument("--type", help="项目类型：skill / cli / app / docs")
    parser.add_argument("--lang", default="zh", choices=["zh", "en"], help="骨架语言，默认 zh")
    parser.add_argument("--addons", help="逗号分隔的附加块，如 ci,faq,changelog,contributing")
    parser.add_argument("--skip", help="逗号分隔的可关块，如 cli-troubleshoot；必选块不能关")
    parser.add_argument("--star-record", action="store_true", help="装配 Star 记录条件块")
    parser.add_argument("--no-toc", action="store_true", help="不自动生成目录，保留 toc 块原文")
    parser.add_argument("--keep-notes", action="store_true", help="保留每个块的写法要点注释")
    parser.add_argument("--no-markers", action="store_true", help="不输出块边界注释")
    parser.add_argument("--out", help="输出文件路径，默认写到标准输出")
    parser.add_argument("--list", action="store_true", help="打印块清单后退出")
    parser.add_argument("--blocks-dir", help="块目录，默认取脚本上一级的 blocks")
    args = parser.parse_args()

    default_dir = pathlib.Path(__file__).resolve().parent.parent / "blocks"
    blocks_dir = pathlib.Path(args.blocks_dir) if args.blocks_dir else default_dir
    manifest = load_manifest(blocks_dir)

    if args.list:
        print_list(manifest)
        return

    if not args.type:
        fail("需要 --type，或用 --list 查看可用块")

    order, used_addons, skipped, conditional_ids, skipped_optional = plan_order(manifest, args)
    auto_toc = not args.no_toc and "toc" in order

    toc_block = ""
    if auto_toc:
        toc_text = block_path(blocks_dir, manifest, "toc").read_text(encoding="utf-8")
        toc_block = extract_lang(toc_text, args.lang, "toc")
        order = [block_id for block_id in order if block_id != "toc"]

    parts = []
    for block_id in order:
        text = block_path(blocks_dir, manifest, block_id).read_text(encoding="utf-8")
        content = extract_lang(text, args.lang, block_id)
        if args.keep_notes:
            notes = block_notes(text)
            if notes:
                content = notes + NL + NL + content
        if not args.no_markers:
            content = "<!-- [block] " + block_id + " -->" + NL + content
        parts.append(content)

    if auto_toc:
        toc_content = build_toc(toc_block, parts)
        if toc_content:
            if not args.no_markers:
                toc_content = "<!-- [block] toc (auto) -->" + NL + toc_content
            head_addon_count = len(
                [name for name in used_addons if manifest["addons"][name].get("slot") == "head"]
            )
            insert_at = 1 + head_addon_count
            parts.insert(insert_at, toc_content)

    output = (NL + NL).join(parts) + NL

    if args.out:
        target = pathlib.Path(args.out)
        target.write_text(output, encoding="utf-8", newline=NL)
    else:
        sys.stdout.write(output)

    label = manifest["types"][args.type].get("label", args.type)
    print("[assemble] 类型：" + label + "（" + args.type + "），语言：" + args.lang, file=sys.stderr)
    print("[assemble] 块：" + ", ".join(order), file=sys.stderr)
    if used_addons:
        print("[assemble] 附加块：" + ", ".join(used_addons), file=sys.stderr)
    for name, reason in skipped:
        print("[assemble] 跳过附加块 " + name + "：" + reason, file=sys.stderr)
    for name, reason in skipped_optional:
        print("[assemble] 关闭可关块 " + name + "：" + reason, file=sys.stderr)
    if not conditional_ids:
        for block_id, cfg in manifest.get("conditional", {}).items():
            print("[assemble] 未装配 " + block_id + "；条件：" + cfg.get("condition", ""), file=sys.stderr)
    if auto_toc:
        print("[assemble] 目录已自动生成，锚点为推算值，发布前点一遍核对", file=sys.stderr)
    if args.out:
        print("[assemble] 已写入 " + str(pathlib.Path(args.out).resolve()), file=sys.stderr)


if __name__ == "__main__":
    main()
