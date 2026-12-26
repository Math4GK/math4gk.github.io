"""Regression tests for the Markdown style checker."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_docs import check_file, nav_paths


class CheckDocsTests(unittest.TestCase):
    def check(self, text: str) -> list[str]:
        path = Path("sample.md")
        with patch.object(Path, "read_bytes", return_value=text.encode("utf-8")):
            return [issue.rule for issue in check_file(path)]

    def test_valid_document_with_nested_answer_and_figure(self) -> None:
        text = (
            '# 示例\n\n## 定义\n\n!!! note "向量的定义"\n\n'
            '    向量 $\\boldsymbol{a}$ 的模为 $1$．\n\n'
            '!!! question "思考"\n\n    是否成立？\n\n'
            '    ??? info "答案"\n\n        成立．\n\n'
            '下图表示向量：\n\n``` asy align="center"\nsize(4cm);\n```\n\n'
            '---\n\n## 性质\n\n由定义可知：\n\n$$\n1=1.\n$$\n'
        )
        self.assertEqual(self.check(text), [])

    def test_detects_structure_spacing_and_footnotes(self) -> None:
        text = '# 示例\n\n## 定义\n\n有 $x$[^2]。\n\n### 子节\n\n## 性质\n\n$$\n1=1.\n$$\n'
        rules = self.check(text)
        self.assertIn('separator', rules)
        self.assertIn('footnote', rules)
        self.assertIn('punctuation', rules)

    def test_code_example_is_not_checked_as_prose(self) -> None:
        text = '# 示例\n\n## 定义\n\n``` markdown\n## 不检查\n中文。\n```\n'
        self.assertEqual(self.check(text), [])

    def test_checks_figure_context_and_math_indent(self) -> None:
        text = (
            '# 示例\n\n## 定义\n\n下图表示向量．\n\n'
            '``` asy\nsize(4cm);\n```\n\n$$\n  1=1.\n$$\n'
        )
        rules = self.check(text)
        self.assertIn('figure', rules)
        self.assertIn('math', rules)

    def test_checks_encoding_without_modifying_file(self) -> None:
        with patch.object(Path, 'read_bytes', return_value=b'\xef\xbb\xbf# Title\r\n'):
            issues = check_file(Path('sample.md'))
        self.assertEqual([issue.rule for issue in issues].count('encoding'), 2)

    def test_collects_nested_navigation_paths(self) -> None:
        nav = [{'函数': [{'映射': 'function/mapping.md'}]}, {'首页': 'index.md'}]
        self.assertEqual(nav_paths(nav), {'function/mapping.md', 'index.md'})

    def test_detects_unspaced_fence_and_anchor(self) -> None:
        text = '# 示例\n\n## 定义 {#anchor}\n\n```markdown\n示例\n```\n'
        self.assertIn('fence', self.check(text))
        self.assertIn('heading', self.check(text))

    def test_requires_footnote_definitions_at_end(self) -> None:
        text = '# 示例\n\n## 定义\n\n引用[^1]．\n\n[^1]: 注释．\n\n正文．\n'
        self.assertIn('footnote', self.check(text))

    def test_accepts_spaced_anchor_and_final_footnote(self) -> None:
        text = '# 示例\n\n## 定义 { #anchor }\n\n引用[^1]．\n\n[^1]: 注释．\n'
        self.assertEqual(self.check(text), [])

    def test_validates_cross_page_and_same_page_heading_anchors(self) -> None:
        target_text = '# 目标\n\n## 中文标题 { #defined-anchor }\n'
        valid = (
            '# 来源\n\n## 标题 { #local-anchor }\n\n'
            '[跨页](target.md#defined-anchor)与[页内](#local-anchor)．\n'
        )
        invalid = (
            '# 来源\n\n## 标题 { #local-anchor }\n\n'
            '[错误的跨页锚点](target.md#中文标题)与[错误的页内锚点](#missing)．\n'
        )
        with patch.object(Path, 'is_file', return_value=True), patch.object(Path, 'read_text', return_value=target_text):
            self.assertEqual(self.check(valid), [])
            issues = [issue for issue in self.check(invalid) if issue == 'link']
        self.assertEqual(len(issues), 2)

    def test_ignores_anchor_in_fenced_example(self) -> None:
        target_text = '# 目标\n\n``` markdown\n## 示例 { #example-only }\n```\n'
        source_text = '# 来源\n\n## 标题\n\n[示例](target.md#example-only)．\n'
        with patch.object(Path, 'is_file', return_value=True), patch.object(Path, 'read_text', return_value=target_text):
            self.assertIn('link', self.check(source_text))


if __name__ == '__main__':
    unittest.main()
