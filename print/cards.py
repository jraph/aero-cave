"""Render local study cards. Usage: python cards.py INPUT.json OUTPUT.pdf"""
import json
import os
import re
import sys
from io import BytesIO
from pathlib import Path

from reportlab.lib.pagesizes import A5
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def register_fonts():
    directory = Path(os.environ.get("CAVE_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
    for name in ("DejaVuSans", "DejaVuSans-Bold"):
        path = directory / (name + ".ttf")
        if not path.is_file():
            raise FileNotFoundError(f"Missing {path}. Set CAVE_FONT_DIR to the DejaVu Sans folder.")
        pdfmetrics.registerFont(TTFont(name, str(path)))


W, H = A5
NAVY, INK, GREY = "#1D3A6B", "#15171A", "#555B66"
PURPLE, GOLD = "#74219C", "#FFE07A"


def note_index(root):
    """Resolve stable note IDs to Markdown lines in a local checkout."""
    result = {}
    for directory in ("kb", "cheatsheets"):
        for path in (root / directory).rglob("*.md"):
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                match = re.match(r"^\s*<!--\s*id:\s*([\w.-]+)", line)
                if match:
                    result.setdefault(match[1], []).append((path.relative_to(root), n))
    return result


def leader_positions(anchors):
    """Keep scale anchors fixed. Reserve space for all labels below each row."""
    if (len(anchors)-1)*13 > 446:
        raise ValueError("Too many scale labels")
    last = 70
    for i, anchor in enumerate(anchors):
        ceiling = 529 - (len(anchors)-1-i)*13
        last = min(ceiling, max(last+13, anchor))
        yield last


def render(cards, root=None):
    register_fonts()
    stream = BytesIO()
    pdf = Canvas(stream, pagesize=A5, invariant=True)
    ids = set()
    notes = None
    root = root or Path(__file__).resolve().parents[1]

    def box(x, y, width, height, color, radius=0):
        pdf.setFillColor(color)
        pdf.roundRect(x, H-y-height, width, height, radius, fill=1, stroke=0)

    def label(x, y, value, width, size=9, color=INK, bold=False):
        face = "DejaVuSans-Bold" if bold else "DejaVuSans"
        glyphs = pdfmetrics.getFont(face).face.charToGlyph
        for char in value:
            if not char.isprintable() or not glyphs.get(ord(char)):
                raise ValueError(f"{code}: unsupported U+{ord(char):04X} in {face}")
        if pdf.stringWidth(value, face, size) > width:
            raise ValueError(f"{code}: label exceeds column at {size} pt. Shorten or split: {value}")
        pdf.setFillColor(color)
        pdf.setFont(face, size)
        pdf.drawString(x, H-y, value)

    if not cards:
        raise ValueError("Empty deck")
    for card in cards:
        code = card["id"]
        if not code or code in ids:
            raise ValueError(f"Missing or duplicate ID: {code}")
        ids.add(code)
        box(374, 8, 32, 25, NAVY, 4)
        label(380, 25, code, 23, 11, "white", True)
        label(14, 20, card["category"].upper(), 350, 8, NAVY, True)
        label(14, 39, card["title"], 350, 16, INK, True)
        box(14, 46, W-28, 1.6, INK)
        if card["layout"] == "procedure":
            y = 55
            for heading, steps in card["sections"]:
                label(14, y+10, heading.upper(), 390, 9, NAVY, True)
                box(14, y+14, W-28, 1, NAVY)
                y += 17
                for i, (phase, lines, call) in enumerate(steps, 1):
                    if not lines or i > 9:
                        raise ValueError(f"{code}: use 1-9 steps per section and nonempty lines")
                    box(14, y+4, 12, 12, NAVY, 6)
                    label(17, y+13, str(i), 6, 8, "white", True)
                    label(31, y+13, phase.upper(), 65, 8, NAVY, True)
                    right = W-14
                    if call:
                        width = pdf.stringWidth(call, "DejaVuSans-Bold", 8.5)+10
                        right -= width
                        box(right, y+3, width, 14, GOLD, 3)
                        label(right+5, y+13, call, width-9, 8.5, INK, True)
                    for j, line in enumerate(lines):
                        label(100, y+13+j*12, line, (W-14 if j else right)-105)
                    y += 12*len(lines)+9
                    box(14, y, W-28, .45, "#CFD4DC")
                y += 7
            if y > 559:
                raise ValueError(f"{code}: too many procedure rows")
        elif card["layout"] == "reference":
            low, high, step = card["scale"]
            if not 0 < step <= high-low <= 30*step:
                raise ValueError("Invalid scale or excess ticks")
            label(14, 64, card["unit"], 148, 8, NAVY, True)
            box(39, 83, 3, 446, NAVY)
            def pos(v):
                if not low <= v <= high:
                    raise ValueError(f"{code}: outside scale")
                return 529-446*(v-low)/(high-low)
            for lane, band in enumerate(card.get("bands", [])):
                start, end, color = band
                if lane >= 3 or start >= end or not re.fullmatch("#[0-9a-fA-F]{6}", color):
                    raise ValueError("Invalid scale band")
                box(33+lane*3, pos(end), 3, pos(start)-pos(end), color)
            for tick in range(low, high+1, step):
                y = pos(tick)
                label(12, y+3, str(tick), 20, 8, GREY)
                box(42, y, 5, .6, GREY)
            marks = sorted(card["marks"], key=lambda m: -m[0])
            anchors = [pos(mark[0]) for mark in marks]
            positions = leader_positions(anchors) if card.get("leaders") else anchors
            last = 60
            for (v, name, source), anchor, y in zip(marks, anchors, positions):
                if y-last < 13:
                    raise ValueError(f"{code}: scale labels overlap at {v}")
                last = y
                color = {"base": INK, "local": PURPLE, "red": "#B42318", "blue": "#1751A3"}[source]
                pdf.setStrokeColor(color)
                pdf.setLineWidth(.6)
                pdf.lines([(42, H-anchor, 48, H-anchor), (48, H-anchor, 60, H-y),
                           (60, H-y, 64, H-y)])
                label(66, y+3, f"{v}  {name}" + (" *" if source == "local" else ""), 96, 9, color, True)
            if any(mark[2] == "local" for mark in marks):
                label(14, 550, "Purple = local (*)", 145, 8, PURPLE)
            y = 54
            for heading, rows in card["sections"]:
                box(166, y, W-180, 15, INK)
                label(171, y+11, heading.upper(), 229, 8, "white", True)
                y += 15
                for key, value in rows:
                    label(168, y+11, key, 91, 8.5, GREY)
                    label(263, y+11, value, 141, 8.5, INK, True)
                    y += 15
                    box(166, y, W-180, .45, "#CFD4DC")
                y += 6
            if y > 559:
                raise ValueError(f"{code}: too many panel rows")
        else:
            raise ValueError("Unknown layout")
        box(14, 563, W-28, .6, GREY)
        label(14, 578, "STUDY ONLY   |   "+card["source"], W-28, 8, GREY)
        refs = card.get("notes", [])
        if len(refs) > 3:
            raise ValueError(f"{code}: maximum three note links")
        if refs and notes is None:
            notes = note_index(root)
        for i, ref in enumerate(refs):
            if len(notes.get(ref, [])) != 1:
                raise ValueError(f"{code}: missing or ambiguous note {ref}")
            path, line = notes[ref][0]
            x = 14 + i*130
            label(x, 590, ref, 128, 7, NAVY)
            url = f"https://github.com/jraph/aero-cave/blob/main/{path.as_posix()}#L{line}"
            pdf.linkURL(url, (x, H-593, x+128, H-582), relative=0)
        pdf.showPage()
    pdf.save()
    return stream.getvalue()


if __name__ == "__main__":
    source, output = map(Path, sys.argv[1:])
    if output.suffix.lower() != ".pdf" or source.resolve() == output.resolve():
        raise ValueError("Choose a separate PDF output")
    output.write_bytes(render(json.loads(source.read_text(encoding="utf-8"))))
