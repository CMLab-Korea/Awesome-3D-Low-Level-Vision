"""Render the taxonomy SVG from the HTML paper tables in README.md."""

from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
import re
import textwrap
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "imgs" / "paper_taxonomy.svg"
CATEGORIES = {
    "4.1": "Super-Resolution",
    "4.2": "Deblurring",
    "4.3": "Weather Degradation Removal",
    "4.4": "Restoration",
    "4.5.1": "Low-light Enhancement",
}
HEADING = re.compile(r"^#{1,6}[ \t]+(\d+(?:\.\d+)*)\.?[ \t]*(.*?)[ \t]*$", re.MULTILINE)
PAPER_COLUMNS = ("Title", "Publication", "Date", "Tags")


class TableRows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
        elif tag in ("th", "td") and self.row is not None:
            self.cell = []
        elif tag == "br" and self.cell is not None:
            self.cell.append(" ")

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(tuple(self.row))
            self.row = None


@dataclass(frozen=True)
class Paper:
    title: str
    venue: str
    year: str


def read_papers(readme):
    """Return one subgroup and paper record per included README row."""
    blocks = {key: [] for key in CATEGORIES}
    headings = list(HEADING.finditer(readme))
    for i, heading in enumerate(headings):
        number, label = heading.groups()
        category = next(
            (key for key in CATEGORIES if number == key or number.startswith(key + ".")),
            None,
        )
        if category is None:
            continue
        end = headings[i + 1].start() if i + 1 < len(headings) else len(readme)
        block = readme[heading.end():end]
        parser = TableRows()
        parser.feed(block)
        parser.close()
        if not parser.rows:
            if "<table" in block.lower():
                raise ValueError(f"No rows parsed in the table under {number}")
            continue
        if parser.rows[0] != PAPER_COLUMNS:
            raise ValueError(f"Unexpected paper table columns under {number}: {parser.rows[0]}")
        papers = []
        for row in parser.rows[1:]:
            if len(row) != 4 or not row[0]:
                raise ValueError(f"Invalid paper row under {number}: {row}")
            papers.append(Paper(*row[:3]))
        if papers:
            subgroup = label if number != category else ""
            blocks[category].append((subgroup.replace("Pysics-based", "Physics-based"), papers))
    if missing := [CATEGORIES[key] for key, groups in blocks.items() if not groups]:
        raise ValueError("No paper rows found for: " + ", ".join(missing))
    return blocks


WIDTH, MARGIN, GUTTER = 1360, 36, 24
COL_WIDTH = (WIDTH - 2 * MARGIN - GUTTER) // 2
WRAP = 66


def paper_lines(paper):
    venue = " ".join(x for x in (paper.venue, paper.year) if x and x != "-")
    return textwrap.wrap(f"{paper.title} ({venue})" if venue else paper.title, width=WRAP)


def render(blocks):
    def category_height(groups):
        return 67 + sum(
            (27 if label else 0) + sum(16 * len(paper_lines(paper)) + 6 for paper in papers)
            for label, papers in groups
        )

    entries = list(blocks.items())
    heights = [category_height(groups) + GUTTER for _, groups in entries]
    split = min(range(1, len(entries)), key=lambda n: abs(sum(heights[:n]) - sum(heights[n:])))
    height = 107 + max(sum(heights[:split]), sum(heights[split:]))
    count = sum(len(papers) for groups in blocks.values() for _, papers in groups)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" '
        f'width="{WIDTH}" height="{height}" role="img" aria-labelledby="title description">',
        '<title id="title">3D Low-Level Vision Paper Taxonomy</title>',
        f'<desc id="description">{count} README paper entries grouped by task. '
        'Detail Enhancement and Texture Enhancement are excluded.</desc>',
        '<style>text{font-family:system-ui,-apple-system,sans-serif}'
        '.title{font-size:32px;font-weight:700;fill:#11233d}'
        '.summary{font-size:15px;fill:#435572}'
        '.category{font-size:20px;font-weight:700;fill:#153454}'
        '.group{font-size:15px;font-weight:650;fill:#1d5675}'
        '.paper{font-size:13.5px;fill:#172740}</style>',
        f'<rect width="{WIDTH}" height="{height}" rx="18" fill="#f0f5fa"/>',
        f'<text class="title" x="{MARGIN}" y="53">3D Low-Level Vision Paper Taxonomy</text>',
        f'<text class="summary" x="{MARGIN}" y="80">{count} paper entries · '
        f'{len(CATEGORIES)} research areas</text>',
    ]
    for column, items in enumerate((entries[:split], entries[split:])):
        x, y = MARGIN + column * (COL_WIDTH + GUTTER), 105
        for key, groups in items:
            card_height = category_height(groups)
            n = sum(len(papers) for _, papers in groups)
            out.extend((
                f'<rect x="{x}" y="{y}" width="{COL_WIDTH}" height="{card_height}" '
                'rx="12" fill="#ffffff" stroke="#d0deec"/>',
                f'<text class="category" x="{x+24}" y="{y+35}">{escape(CATEGORIES[key])}</text>',
                f'<text class="summary" x="{x+COL_WIDTH-24}" y="{y+35}" '
                f'text-anchor="end">{n}</text>',
            ))
            cursor = y + 65
            for label, papers in groups:
                if label:
                    out.append(f'<text class="group" x="{x+24}" y="{cursor}">{escape(label)}</text>')
                    cursor += 27
                for paper in papers:
                    lines = paper_lines(paper)
                    out.append(f'<circle cx="{x+28}" cy="{cursor-4}" r="2.4" fill="#3784a3"/>')
                    for line in lines:
                        out.append(f'<text class="paper" x="{x+40}" y="{cursor}">{escape(line)}</text>')
                        cursor += 16
                    cursor += 6
            y += card_height + GUTTER
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    OUTPUT.write_text(render(read_papers((ROOT / "README.md").read_text(encoding="utf-8"))),
                      encoding="utf-8")
