"""检查 docs/about/documentation-standards.md 中可机械判定的要求．

在任意目录运行 ``python scripts/check_docs.py``；默认检查 docs/ 下的数学正文，
也可传入文件或目录．数学正确性、术语首次出现和语气等仍需人工审阅．
脚本只读，不修改文件，也不代替 ``zensical build --strict``．
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
HEADING = re.compile(r"^(#{1,6}) (.+?)\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
SPACED_ATTRIBUTE = re.compile(r"\{ #[a-z0-9-]+ \}$")
ADMONITION = re.compile(r'^([ ]*)(!!!|\?\?\?\+?) (note|question|info|example) "([^"]+)"\s*$')
FOOTNOTE_DEF = re.compile(r"^\[\^(\d+)\]: (.+)$")
FOOTNOTE_REF = re.compile(r"\[\^(\d+)\]")
INLINE_CODE = re.compile(r"(`+)(.*?)\1")
INLINE_MATH = re.compile(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)")
HAN = r"[\u3400-\u9fff]"
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
EXPLICIT_ANCHOR = re.compile(r"\{ #([a-z0-9-]+) \}$")


@dataclass(frozen=True)
class Issue:
    path: Path
    line: int
    rule: str
    message: str

    def __str__(self) -> str:
        try:
            path = self.path.relative_to(ROOT)
        except ValueError:
            path = self.path
        return f"{path}:{self.line}: {self.rule}: {self.message}"


def blank_code_and_math(line: str) -> str:
    """Preserve character positions while hiding inline code and TeX."""
    line = INLINE_CODE.sub(lambda m: " " * len(m.group()), line)
    return INLINE_MATH.sub(lambda m: " " * len(m.group()), line)


def is_math_page(path: Path) -> bool:
    return (
        path.is_relative_to(DOCS)
        and not path.name.startswith(".")
        and path.name != "index.md"
        and path.parent != DOCS / "about"
    )


def heading_anchors(text: str) -> set[str]:
    """Collect explicit heading anchors, ignoring fenced examples."""
    anchors: set[str] = set()
    fence_char = ""
    fence_length = 0
    for line in text.splitlines():
        fence = FENCE.match(line)
        if fence_char:
            if fence and fence.group(1)[0] == fence_char and len(fence.group(1)) >= fence_length and not fence.group(2).strip():
                fence_char = ""
            continue
        if fence:
            fence_char, fence_length = fence.group(1)[0], len(fence.group(1))
            continue
        heading = HEADING.match(line)
        if heading and (anchor := EXPLICIT_ANCHOR.search(heading.group(2))):
            anchors.add(anchor.group(1))
    return anchors


def check_file(path: Path, *, math_page: bool = True) -> list[Issue]:
    issues: list[Issue] = []

    def report(line: int, rule: str, message: str) -> None:
        issues.append(Issue(path, line, rule, message))

    try:
        data = path.read_bytes()
        text = data.decode("utf-8")
    except (OSError, UnicodeError) as exc:
        report(1, "encoding", f"无法以 UTF-8 读取：{exc}")
        return issues
    if data.startswith(b"\xef\xbb\xbf"):
        report(1, "encoding", "不应包含 UTF-8 BOM")
    if b"\r" in data:
        report(1, "encoding", "换行须为 LF")
    if data and not data.endswith(b"\n"):
        report(text.count("\n") + 1, "encoding", "文件末尾须保留换行")
    if not math_page:
        return issues
    anchor_cache: dict[Path, set[str]] = {path: heading_anchors(text)}
    relative = path.relative_to(DOCS) if path.is_relative_to(DOCS) else Path(path.name)
    if not NAME.fullmatch(path.name) or any(
        not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", part)
        for part in relative.parts[:-1]
    ):
        report(1, "filename", "文档路径应使用小写英文单词和连字符")

    lines = text.splitlines()
    headings: list[tuple[int, int]] = []
    separators: list[int] = []
    references: dict[str, list[int]] = {}
    definitions: dict[str, int] = {}
    fence_char = ""
    fence_length = 0
    fence_kind = ""
    fence_start = 0
    math_start = 0
    math_indent = 0
    in_math = False
    current_admonition: tuple[int, str, int] | None = None
    pending_admonition: tuple[int, int] | None = None
    asy_closing: int | None = None
    footnote_section = False
    footnote_last = 0

    for number, raw in enumerate(lines, 1):
        line = raw.rstrip()
        stripped = line.strip()
        indent = len(raw) - len(raw.lstrip(" "))
        if "\t" in raw:
            report(number, "indent", "不得使用制表符")
        if raw != line:
            report(number, "whitespace", "行末不得有空格")

        fence = FENCE.match(line)
        if fence_char:
            if fence and fence.group(1)[0] == fence_char and len(fence.group(1)) >= fence_length and not fence.group(2).strip():
                fence_char = ""
                if fence_kind == "asy":
                    asy_closing = number
            continue
        if fence:
            fence_char, fence_length = fence.group(1)[0], len(fence.group(1))
            fence_kind = fence.group(2).strip().split(" ", 1)[0]
            fence_start = number
            if fence.group(2) and not fence.group(2).startswith(" "):
                report(number, "fence", "围栏标记与语言及参数之间须留空格")
            if fence_kind == "asy":
                if 'align="center"' not in fence.group(2):
                    report(number, "figure", 'asy 图示须使用 align="center"')
                previous = lines[number - 3].strip() if number > 2 else ""
                if number < 3 or lines[number - 2].strip() or not previous.endswith("："):
                    report(number, "figure", "图前说明须以中文冒号结尾")
            continue

        if stripped == "$$":
            if not in_math:
                in_math, math_start, math_indent = True, number, indent
                if number > 1 and lines[number - 2].strip():
                    report(number, "math", "公式块前须有空行")
            else:
                in_math = False
                if indent != math_indent:
                    report(number, "math", "公式块定界符缩进不一致")
                if number < len(lines) and lines[number].strip():
                    report(number, "math", "公式块后须有空行")
            continue
        if in_math:
            if indent != math_indent:
                report(number, "math", "公式内容须与定界符同级缩进")
            for token in (r"\begin{align", r"\fbox", r"\vec", r"\neq", r"\le "):
                if token in stripped:
                    report(number, "notation", f"公式中不使用 {token}")
            continue

        if pending_admonition and stripped:
            start, base = pending_admonition
            if number != start + 2 or indent < base + 4:
                report(start, "admonition", "提示框指令之后须空一行，内容缩进 4 个空格")
            pending_admonition = None
        if asy_closing and stripped:
            if number != asy_closing + 2:
                report(asy_closing, "figure", "图示代码块之后须有空行")
            asy_closing = None

        admonition = ADMONITION.match(line)
        if admonition:
            base, _marker, kind, _ = admonition.groups()
            base_len = len(base)
            if base_len % 4:
                report(number, "indent", "提示框缩进须为 4 的倍数")
            if kind == "info" and (not current_admonition or current_admonition[1] != "question" or base_len != current_admonition[2] + 4):
                report(number, "admonition", "答案须在思考框内缩进 4 个空格")
            if kind == "question":
                current_admonition = (number, kind, base_len)
            pending_admonition = (number, base_len)
        elif stripped and current_admonition and indent <= current_admonition[2]:
            current_admonition = None

        heading = HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            headings.append((number, level))
            title = heading.group(2)
            if re.search(r"\s+\{\s*#[^}]+\}$", title):
                if not SPACED_ATTRIBUTE.search(title):
                    report(number, "heading", "标题属性列表写作 { #anchor }，花括号内留空格")
                title = re.sub(r"\s+\{\s*#[^}]+\}$", "", title)
            if re.match(r"\d+[.、 ]", title) or re.search(r"[．。！？：:]$", title):
                report(number, "heading", "标题不得带序号或句末标点")
            if number > 1 and lines[number - 2].strip():
                report(number, "spacing", "标题前须有空行")
            if number < len(lines) and lines[number].strip():
                report(number, "spacing", "标题后须有空行")
        if stripped == "---" and indent == 0:
            separators.append(number)
            if number == 1 or number == len(lines) or lines[number - 2].strip() or lines[number].strip():
                report(number, "separator", "分隔线上下须各有空行")
        if number == 1 and stripped == "---":
            report(number, "front-matter", "数学正文不使用 front matter")

        definition = FOOTNOTE_DEF.match(line)
        if definition:
            key = definition.group(1)
            if key in definitions:
                report(number, "footnote", f"脚注 [^{key}] 重复定义")
            definitions[key] = number
            if not definition.group(2).endswith("．"):
                report(number, "footnote", "脚注定义应以全角句点结尾")
            if footnote_last and number != footnote_last + 1:
                report(number, "footnote", "脚注定义在文末连续排列")
            if not footnote_section and number > 1 and lines[number - 2].strip():
                report(number, "footnote", "脚注区与正文之间须空一行")
            footnote_section = True
            footnote_last = number
        else:
            if footnote_section and stripped:
                report(number, "footnote", "脚注定义须集中放在文末")
            visible = INLINE_CODE.sub("", line)
            for ref in FOOTNOTE_REF.finditer(visible):
                references.setdefault(ref.group(1), []).append(number)
            visible = blank_code_and_math(visible)
            if "。" in visible:
                report(number, "punctuation", "中文句末使用 ．，不得使用 。")
            no_code = INLINE_CODE.sub(lambda m: " " * len(m.group()), line)
            for match in INLINE_MATH.finditer(no_code):
                left = no_code[match.start() - 1] if match.start() else ""
                right = no_code[match.end()] if match.end() < len(no_code) else ""
                if re.fullmatch(HAN, left) or re.fullmatch(HAN, right):
                    report(number, "math-spacing", "行内公式与相邻汉字之间须留空格")
                    break
                if right == " " and match.end() + 1 < len(no_code) and no_code[match.end() + 1] in "，。．；：？！":
                    report(number, "math-spacing", "行内公式与紧随的中文标点之间不留空格")
                    break
            for link in LINK.finditer(no_code):
                destination, separator, fragment = link.group(1).partition("#")
                target = path if not destination else path.parent / destination
                if destination.endswith(".md"):
                    if destination.startswith("/") or not target.is_file():
                        report(number, "link", f"站内页面链接须使用有效相对路径：{destination}")
                        continue
                elif destination:
                    continue  # External links and non-Markdown assets are not checked here.
                if separator:
                    try:
                        if target not in anchor_cache:
                            anchor_cache[target] = heading_anchors(target.read_text(encoding="utf-8"))
                    except (OSError, UnicodeError) as exc:
                        report(number, "link", f"无法读取锚点目标：{target}（{exc}）")
                        continue
                    if fragment not in anchor_cache[target]:
                        report(number, "link", f"目标标题缺少显式锚点：{link.group(1)}")

    if fence_char:
        report(fence_start, "fence", "代码围栏未闭合")
    if in_math:
        report(math_start, "math", "公式块未闭合")
    if not headings or headings[0] != (1, 1) or sum(level == 1 for _, level in headings) != 1:
        report(1, "heading", "数学正文须从唯一的一级标题开始")
    for index, (number, level) in enumerate(headings):
        if index and level > headings[index - 1][1] + 1:
            report(number, "heading", "标题层级不得跳级")
        if level == 2:
            preceding = headings[index - 1][0] if index else 0
            has_separator = any(preceding < sep < number for sep in separators)
            if any(previous_level == 2 for _, previous_level in headings[:index]) and not has_separator:
                report(number, "separator", "后续一级章节前须用 --- 分隔")
            if index == 1 and has_separator:
                report(number, "separator", "第一个一级章节前不使用分隔线")
    for sep in separators:
        next_head = next(((n, level) for n, level in headings if n > sep), None)
        if next_head is None or next_head[1] != 2 or any(line.strip() for line in lines[sep:next_head[0] - 1]):
            report(sep, "separator", "--- 仅用于一级章节之间")
    for key, refs in references.items():
        if key not in definitions:
            report(refs[0], "footnote", f"[^{key}] 缺少定义")
    for key, line in definitions.items():
        if key not in references:
            report(line, "footnote", f"[^{key}] 未被引用")
    if definitions and list(map(int, definitions)) != list(range(1, len(definitions) + 1)):
        report(1, "footnote", "脚注编号须从 1 连续递增")
    return issues


def nav_paths(value: object) -> set[str]:
    if isinstance(value, str):
        return {value}
    if isinstance(value, list):
        return set().union(*(nav_paths(item) for item in value))
    if isinstance(value, dict):
        return set().union(*(nav_paths(item) for item in value.values()))
    return set()


def discover(paths: list[Path]) -> list[Path]:
    if paths:
        return sorted({
            file.resolve()
            for path in paths
            for file in (path.rglob("*.md") if path.is_dir() else [path])
            if not file.name.startswith(".") or path.is_file()
        })
    return sorted(file for file in DOCS.rglob("*.md") if is_math_page(file))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="文档文件或目录；默认检查 docs/ 下数学正文")
    parser.add_argument("--no-nav", action="store_true", help="跳过导航登记检查")
    args = parser.parse_args(argv)
    files = discover(args.paths)
    if not files:
        parser.error("没有找到可检查的 Markdown 文件")
    issues: list[Issue] = []
    for path in files:
        if not path.is_file():
            issues.append(Issue(path, 1, "path", "文件不存在"))
            continue
        issues.extend(check_file(path, math_page=is_math_page(path)))
    if not args.no_nav:
        try:
            nav = nav_paths(tomllib.loads((ROOT / "zensical.toml").read_text(encoding="utf-8"))["project"]["nav"])
            for path in files:
                if is_math_page(path) and path.is_relative_to(DOCS) and path.relative_to(DOCS).as_posix() not in nav:
                    issues.append(Issue(path, 1, "nav", "页面未登记到 zensical.toml 的导航中"))
        except (OSError, ValueError, KeyError) as exc:
            issues.append(Issue(ROOT / "zensical.toml", 1, "nav", f"无法读取导航：{exc}"))
    for issue in sorted(issues, key=lambda item: (str(item.path), item.line, item.rule)):
        print(issue)
    print(f"检查 {len(files)} 个文件，发现 {len(issues)} 个问题．")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
