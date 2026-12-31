import html
import pathlib
import re
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle

FONT_DIR = pathlib.Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("Body", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("BodyBold", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Mono", str(FONT_DIR / "DejaVuSansMono-Bold.ttf")))
from reportlab.pdfbase.pdfmetrics import registerFontFamily

registerFontFamily("Body", normal="Body", bold="BodyBold", italic="Body", boldItalic="BodyBold")

BASE = ParagraphStyle("base", fontName="Body", fontSize=9.5, leading=13.5, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=BASE, fontName="BodyBold", fontSize=16, leading=20, spaceBefore=6, spaceAfter=8, textColor=colors.HexColor("#1b2a41"))
H2 = ParagraphStyle("h2", parent=BASE, fontName="BodyBold", fontSize=12.5, leading=16, spaceBefore=12, spaceAfter=5, textColor=colors.HexColor("#1b2a41"))
H3 = ParagraphStyle("h3", parent=BASE, fontName="BodyBold", fontSize=10.5, leading=14, spaceBefore=8, spaceAfter=4)
CELL = ParagraphStyle("cell", parent=BASE, fontSize=7.8, leading=10, spaceAfter=0)
CELLH = ParagraphStyle("cellh", parent=CELL, fontName="BodyBold")
BULLET = ParagraphStyle("bullet", parent=BASE, leftIndent=12, bulletIndent=2)


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`([^`]+)`", r'<font face="Mono" size="8.5">\1</font>', text)
    return text


def table_block(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|?\s*:?-{3,}", r.strip())]
    width = A4[0] - 36 * mm
    ncol = max(len(r) for r in cells)
    data = []
    for i, r in enumerate(cells):
        r = r + [""] * (ncol - len(r))
        style = CELLH if i == 0 else CELL
        data.append([Paragraph(inline(c), style) for c in r])
    t = Table(data, colWidths=[width / ncol] * ncol, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa5b1")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6ebf1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    return [t, Spacer(1, 6)]


def render(md):
    story = []
    para = []
    table = []
    code = []
    in_code = False

    def flush_para():
        if para:
            story.append(Paragraph(inline(" ".join(para)), BASE))
            para.clear()

    def flush_table():
        if table:
            story.extend(table_block(table))
            table.clear()

    for raw in md.splitlines():
        line = raw.rstrip()
        if line.strip().startswith("```"):
            if in_code:
                story.append(Preformatted("\n".join(code), ParagraphStyle("pre", fontName="Mono", fontSize=7.5, leading=9.5, leftIndent=6)))
                story.append(Spacer(1, 4))
                code.clear()
            in_code = not in_code
            continue
        if in_code:
            code.append(line)
            continue
        if line.startswith("|"):
            flush_para()
            table.append(line)
            continue
        flush_table()
        if not line.strip():
            flush_para()
            continue
        if line.startswith("### "):
            flush_para(); story.append(Paragraph(inline(line[4:]), H3))
        elif line.startswith("## "):
            flush_para(); story.append(Paragraph(inline(line[3:]), H2))
        elif line.startswith("# "):
            flush_para(); story.append(Paragraph(inline(line[2:]), H1))
        elif line.startswith("- "):
            flush_para(); story.append(Paragraph(inline(line[2:]), BULLET, bulletText="•"))
        elif re.match(r"^\d+\. ", line):
            flush_para()
            num, rest = line.split(". ", 1)
            story.append(Paragraph(inline(rest), BULLET, bulletText=f"{num}."))
        else:
            para.append(line.strip())
    flush_para()
    flush_table()
    return story


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Body", 7.5)
    canvas.setFillColor(colors.HexColor("#5b6670"))
    canvas.drawString(18 * mm, 10 * mm, "BetPawa Ghana: odds and payout transparency. PARTIAL report, 2026-12-31 UTC. No login, no bets.")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"page {doc.page}")
    canvas.restoreState()


def main():
    src = pathlib.Path(sys.argv[1])
    dst = pathlib.Path(sys.argv[2])
    doc = SimpleDocTemplate(str(dst), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title="BetPawa Ghana: odds and payout transparency (partial)", author="Arena agent")
    doc.build(render(src.read_text(encoding="utf-8")), onFirstPage=footer, onLaterPages=footer)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
