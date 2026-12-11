#!/usr/bin/env python3
"""README / About / topics 交付前自检脚本。

零第三方依赖，Python 3.10+。在把仓库发布到 GitHub 前跑一遍，拦住残留占位符、
不合规的 About 分隔写法和非 kebab-case 的 topics。

用法：
    python check_readme.py --readme ../README.md
    python check_readme.py --about "中文描述 | English restatement"
    python check_readme.py --topics agent-skill,markdown,readme

退出码：全部通过为 0，存在问题为 1。
"""

import argparse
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
    ("...", "裸英文省略号占位"),
]

BANNED_TOPIC_WORDS = {"awesome", "best", "tool", "software", "learning", "popular"}


def check_readme(path: str) -> list[str]:
    """扫描 README，返回残留占位符问题清单。"""
    issues: list[str] = []
    text = pathlib.Path(path).read_text(encoding="utf-8")
    for pattern, label in REGEX_PATTERNS:
        for match in re.finditer(pattern, text):
            issues.append(f"{label}: {match.group(0)}")
    for marker, label in LITERAL_MARKERS:
        if marker in text:
            issues.append(f"{label}: {marker}")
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
        issues.append(f"About 过长（{len(text)} 字符，建议不超过 350）")
    return issues


def check_topics(csv: str) -> list[str]:
    """校验 topics：kebab-case、不含禁用泛词。"""
    issues: list[str] = []
    for topic in (t.strip() for t in csv.split(",") if t.strip()):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", topic):
            issues.append(f"非 kebab-case: {topic}")
        if topic in BANNED_TOPIC_WORDS:
            issues.append(f"禁用泛词: {topic}")
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(description="README / About / topics 交付前自检")
    parser.add_argument("--readme", help="README 文件路径")
    parser.add_argument("--about", help="About 描述文本")
    parser.add_argument("--topics", help="逗号分隔的 topics 列表")
    args = parser.parse_args()

    failures = 0

    if args.readme:
        issues = check_readme(args.readme)
        if issues:
            failures += len(issues)
            print("[FAIL] README 存在残留占位符：")
            for item in issues:
                print("  -", item)
        else:
            print("[PASS] README 无残留占位符")

    if args.about:
        issues = check_about(args.about)
        if issues:
            failures += len(issues)
            print("[FAIL] About 不通过：")
            for item in issues:
                print("  -", item)
        else:
            print("[PASS] About 格式通过")

    if args.topics:
        issues = check_topics(args.topics)
        if issues:
            failures += len(issues)
            print("[FAIL] topics 不通过：")
            for item in issues:
                print("  -", item)
        else:
            print("[PASS] topics 格式通过")

    if failures:
        print(f"\nRESULT: FAIL ({failures})")
        sys.exit(1)

    print("\nRESULT: PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
