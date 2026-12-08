import unittest
from xml.etree import ElementTree

from build_taxonomy import CATEGORIES, read_papers, render, split_lanes

SVG = {"s": "http://www.w3.org/2000/svg"}


def table(title):
    return f"""<table>
<tr><th>Title</th><th>Publication</th><th>Date</th><th>Tags</th></tr>
<tr><td><a href="example">{title}</a></td><td>CVPR</td><td>2026</td><td>-</td></tr>
</table>
"""


def fixture():
    return "".join(f"### {key}. {label}\n{table(label + ' paper')}" for key, label in CATEGORIES.items())


class TaxonomyTest(unittest.TestCase):
    def test_reads_only_allowed_paper_tables(self):
        readme = (
            fixture()
            + "### 4.5.2. Detail Enhancement\n" + table("Detail paper")
            + "### 4.5.3. Texture Enhancement\n" + table("Texture paper")
            + "## 5. Experimental Setup\n" + table("Evaluation paper")
        )
        blocks = read_papers(readme)
        self.assertEqual(tuple(blocks), tuple(CATEGORIES))
        svg = render(blocks)
        root = ElementTree.fromstring(svg)
        paper_titles = [x.text for x in root.findall("s:g[@class='paper']/s:title", SVG)]
        self.assertEqual(len(paper_titles), len(CATEGORIES))
        self.assertEqual(len(root.findall("s:g[@class='category']", SVG)), len(CATEGORIES))
        self.assertGreater(len(root.findall("s:g[@class='edges']/s:path", SVG)), len(CATEGORIES))
        for label in CATEGORIES.values():
            self.assertIn(label + " paper — CVPR 2026", paper_titles)
        for title in ("Detail paper", "Texture paper", "Evaluation paper"):
            self.assertNotIn(title, svg)

    def test_uses_subcategory_and_keeps_escaped_title(self):
        readme = "### 4.2.1. Motion Deblurring\n" + table("Light &amp; Motion") + fixture()
        blocks = read_papers(readme)
        self.assertEqual(blocks["4.2"][0][0], "Motion Deblurring")
        self.assertIn("Light &amp; Motion — CVPR 2026", render(blocks))

    def test_balances_long_branches_without_reordering(self):
        lanes = list(split_lanes(list(range(23))))
        self.assertEqual([len(lane) for lane in lanes], [8, 8, 7])
        self.assertEqual([paper for lane in lanes for paper in lane], list(range(23)))

    def test_fails_if_expected_paper_table_disappears(self):
        readme = fixture().replace(table("Restoration paper"), "")
        with self.assertRaisesRegex(ValueError, "Restoration"):
            read_papers(readme)

    def test_fails_for_incomplete_row(self):
        with self.assertRaisesRegex(ValueError, "Invalid paper row"):
            read_papers(fixture().replace("<td>2026</td>", "", 1))


if __name__ == "__main__":
    unittest.main()
