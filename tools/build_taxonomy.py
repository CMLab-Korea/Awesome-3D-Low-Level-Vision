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


MARGIN = 27
LANE_WIDTH = 166
CATEGORY_GAP = 18
PAPER_WIDTH = 144
PAPER_HEIGHT = 69
PAPER_STEP = 85
MAX_PAPERS_PER_LANE = 11


def split_lanes(papers):
    """Distribute a long subgroup over balanced sibling columns."""
    count = (len(papers) + MAX_PAPERS_PER_LANE - 1) // MAX_PAPERS_PER_LANE
    size, extra = divmod(len(papers), count)
    offset = 0
    for lane in range(count):
        end = offset + size + (lane < extra)
        yield papers[offset:end]
        offset = end


def paper_lines(paper):
    acronym, sep, _ = paper.title.partition(":")
    # Preserve the full title in the SVG metadata and README table.
    name = acronym if sep and len(acronym) <= 28 else paper.title
    title = textwrap.wrap(name, width=22, max_lines=2, placeholder="…")
    venue = " ".join(x for x in (paper.venue, paper.year) if x and x != "-")
    return title + textwrap.wrap(venue, width=23, max_lines=2, placeholder="…")


def render(blocks):
    category_layout = []
    left = MARGIN
    max_papers = 0
    for key, groups in blocks.items():
        group_layout = []
        category_start = left
        for label, papers in groups:
            lanes = []
            group_start = left
            for lane in split_lanes(papers):
                lanes.append((left, lane))
                left += LANE_WIDTH
                max_papers = max(max_papers, len(lane))
            group_layout.append(((group_start + left) / 2, label, len(papers), lanes))
        category_layout.append(((category_start + left) / 2, key, group_layout))
        left += CATEGORY_GAP

    width = left + MARGIN - CATEGORY_GAP
    root_y, category_y, group_y, paper_y = 22, 111, 207, 319
    height = paper_y + (max_papers - 1) * PAPER_STEP + PAPER_HEIGHT + MARGIN
    count = sum(len(papers) for groups in blocks.values() for _, papers in groups)
    edges = []
    nodes = []

    def branch(x0, y0, x1, y1):
        bend = (y0 + y1) / 2
        edges.append(
            f'<path d="M {x0:g} {y0:g} C {x0:g} {bend:g}, {x1:g} {bend:g}, {x1:g} {y1:g}"/>'
        )

    def box(kind, x, y, w, h, lines, detail=None):
        nodes.append(f'<g class="{kind}">')
        if detail:
            nodes.append(f'<title>{escape(detail)}</title>')
        nodes.append(f'<rect x="{x-w/2:g}" y="{y:g}" width="{w}" height="{h}" rx="3"/>')
        top = y + h / 2 + 4.5 - 8 * (len(lines) - 1)
        for i, line in enumerate(lines):
            nodes.append(f'<text x="{x:g}" y="{top+16*i:g}">{escape(line)}</text>')
        nodes.append("</g>")

    box("root", width / 2, root_y, 274, 50, ["3D Low-Level Vision Paper Taxonomy", f"{count} paper entries"])
    for x, key, groups in category_layout:
        branch(width / 2, root_y + 50, x, category_y)
        box("category", x, category_y, 202, 58,
            textwrap.wrap(CATEGORIES[key], width=23))
        for group_x, label, n_papers, lanes in groups:
            if label:
                branch(x, category_y + 58, group_x, group_y)
                box("group", group_x, group_y, 154, 66,
                    textwrap.wrap(label, width=23) + [f"{n_papers} papers"])
            for lane_x, papers in lanes:
                spine_x = lane_x + 2
                spine_y = paper_y - 12
                last_y = paper_y + (len(papers) - 1) * PAPER_STEP + PAPER_HEIGHT / 2
                branch(group_x if label else x, group_y + 66 if label else category_y + 58,
                       spine_x, spine_y)
                edges.append(f'<path d="M {spine_x:g} {spine_y:g} V {last_y:g}"/>')
                for i, paper in enumerate(papers):
                    y = paper_y + i * PAPER_STEP
                    middle = y + PAPER_HEIGHT / 2
                    edges.append(f'<path d="M {spine_x:g} {middle:g} H {lane_x+14:g}"/>')
                    box("paper", lane_x + 14 + PAPER_WIDTH / 2, y, PAPER_WIDTH, PAPER_HEIGHT,
                        paper_lines(paper), f"{paper.title} — {paper.venue} {paper.year}".strip())

    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-labelledby="title description">',
        '<title id="title">3D Low-Level Vision Paper Taxonomy</title>',
        f'<desc id="description">Branching taxonomy of {count} entries in five research areas. '
        'Detail Enhancement and Texture Enhancement are excluded.</desc>',
        '<style>text{font-family:system-ui,-apple-system,sans-serif;text-anchor:middle;fill:#162334}'
        '.edges{fill:none;stroke:#738397;stroke-width:1.35}'
        '.root rect{fill:#dff1ff;stroke:#3189c3;stroke-width:1.6}'
        '.root text{font-weight:700;font-size:14px}'
        '.category rect{fill:#fff1c9;stroke:#d99524;stroke-width:1.5}'
        '.category text{font-weight:700;font-size:15px}'
        '.group rect{fill:#f2e8f9;stroke:#a06fbd;stroke-width:1.3}'
        '.group text{font-weight:600;font-size:13px}'
        '.paper rect{fill:#e8f4e8;stroke:#72a780;stroke-width:1.15}'
        '.paper text{font-size:12px}</style>',
        f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
        '<g class="edges">', *edges, "</g>", *nodes, "</svg>", "",
    ])


if __name__ == "__main__":
    OUTPUT.write_text(render(read_papers((ROOT / "README.md").read_text(encoding="utf-8"))),
                      encoding="utf-8")
