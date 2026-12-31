#!/usr/bin/env python3
"""Local, network-free smoke tests for the packaged resources and workbook builder."""
import re
import tempfile
import unittest
from pathlib import Path

from new_workbook import ALL, ASSETS, ROOT, build, save


class WorkbookTests(unittest.TestCase):
    def test_all_stages_and_fences(self):
        text = build("从一次咨询开始")
        self.assertEqual(len(list(ASSETS.glob("*.md"))), len(ALL))
        self.assertEqual(re.findall(r"^## (\d\d)", text, re.M), [f"{i:02d}" for i in ALL])
        self.assertEqual(text.count("```") % 2, 0)
        self.assertEqual(text.count("\n# "), 0)
        self.assertIn("〔", text)

    def test_selected_and_preserve(self):
        with tempfile.TemporaryDirectory(dir=".") as folder:
            target = Path(folder) / "本周 需求.md"
            save(target, "真实项目待填", [7, 3, 7])
            previous = target.read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"^## (\d\d)", previous, re.M), ["07", "03"])
            with self.assertRaises(FileExistsError):
                save(target, "另一标题", [1])
            self.assertEqual(target.read_text(encoding="utf-8"), previous)

    def test_invalid_input(self):
        with tempfile.TemporaryDirectory(dir=".") as folder:
            target = Path(folder) / "拒绝写入.md"
            for title, steps in [("", [1]), ("多\n行", [1]), ("主题", []), ("主题", [0]), ("主题", [9])]:
                with self.assertRaises(ValueError):
                    save(target, title, steps)
            with self.assertRaises(ValueError):
                save(target.with_suffix(".txt"), "主题", [1])
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_grid_dimensions(self):
        md = build("提醒", [2], ["订阅", "取消", "确认取消"], ["策略", "数据"])
        self.assertIn("| 支撑面 | 订阅 | 取消 | 确认取消 |", md)
        self.assertIn("| 数据 |  |  |  |", md)
        self.assertNotIn("| 内容 |", md)
        self.assertIn("〔触点 1〕", build("自定义", [2], layers=["支持"]))
        self.assertIn("| 技术 |  |", build("自定义", [2], touchpoints=["提交"]))
        for bad in [["提交"," 提交"],["A|B"],["a\nb"],[],["  "]]:
            with self.assertRaises(ValueError):
                build("错误示范", [2], bad)
        with self.assertRaises(ValueError):
            build("只要验收", [7], ["确认"])
        self.assertNotIn("## 02", build("只做交接", [6]))

    def test_classroom_grid(self):
        for f, head in [("matrix.md", "收到结果"), ("edm.md", "登录账户（如需）")]:
            text = (ROOT / "references" / f).read_text(encoding="utf-8")
            table = text[text.index("| 支撑面 |"):].split("\n\n", 1)[0].splitlines()
            self.assertEqual(len(table), 7)
            self.assertEqual(table[0].split("|")[5].strip(), head)
            self.assertEqual([x.split("|")[1].strip() for x in table[2:]],
                             ["策略", "内容", "产品", "数据", "技术"])
            self.assertTrue(all(row.count("|")==7 for row in table))
        self.assertEqual(table[4].split("|")[5].strip(), "登录后回到明细")
        for f in ["one-page.md", "edm.md"]:
            sample = (ROOT/"references"/f).read_text(encoding="utf-8")
            for term in ("017","240","80","320","950","R4","T6","T7","T8","未验证","查看我的积分"):
                self.assertIn(term, sample)
            self.assertNotRegex(sample, r"1,?280|360|查看并使用积分")
        self.assertIn("未登录", text)
        self.assertIn("直接", text)

    def test_stage_integrity(self):
        for i in ALL:
            text = build("测试", [i])
            self.assertIn("触点", text)
            self.assertIn("面", text)
            size = 0
            for line in text.splitlines():
                if not line.startswith("|"):
                    size = 0
                    continue
                size = size or line.count("|")
                self.assertEqual(size, line.count("|"), line)
        prompts=(ROOT/"references/chat.md").read_text(encoding="utf-8").split("```text")
        for command in prompts[1:]:
            self.assertIn("触点",command.split("```")[0])

    def test_included_excel(self):
        from zipfile import ZipFile
        from xml.etree import ElementTree as ET
        with ZipFile(ASSETS/"点线面-矩阵练习.xlsx") as z:
            self.assertIsNone(z.testzip())
            def values(i):
                sheet = ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml"))
                return {c.get("r"): "".join(c.itertext()) for c in sheet.findall(".//{*}c")}
            empty, case, hand = map(values, (1,2,3))
            self.assertFalse(any(empty.get(c+str(i)) for c in 'BCDEF' for i in range(5,10)))
            self.assertEqual(case['E7'],hand['C5'])
            self.assertEqual(case['E7'],'登录后回到明细')
            self.assertEqual(len([1 for c in 'BCDEF' for i in range(5,10) if case.get(c+str(i))]),25)

    def test_links_and_prompts(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for path in [*ASSETS.glob("*.md"), *(ROOT / "references").glob("*.md")]:
            self.assertIn(str(path.relative_to(ROOT)), skill_text)
        for path in ROOT.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                local = (path.parent / link).resolve()
                self.assertIn(ROOT, local.parents)
                self.assertTrue(local.is_file(), link)
        prompts = (ROOT / "references" / "chat.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"^```text$", prompts, re.M)), 9)


if __name__ == "__main__":
    unittest.main()
