import csv
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.graphics.barcode import code39


PAGE_SIZE = A4

# Match Adobe-style margins

MARGIN_X = 7 * mm
MARGIN_Y = 19 * mm

COLUMNS = 3
ROWS = 7

LABEL_W = 64 * mm
LABEL_H = 38 * mm

COL_GAP = 3 * mm
ROW_GAP = 0 * mm   # if you want a hairline gap, use 0.5*mm

# Typography
FONT_REG = "Helvetica"
FONT_BOLD = "Helvetica-Bold"

SIZE_ID = 9
SIZE_NAME = 9
SIZE_BAR_TEXT = 10
SIZE_UNIT = 8

# Barcode tuning (important for scanning)
BAR_HEIGHT = 10 * mm
MODULE_WIDTH = 0.4 * mm  # slightly thicker = safer scanning

DEFAULT_UNIT = "No. 3 (Auckland City) Squadron, ATC"
HUMAN_READABLE = False


def read_cadets(csv_path: str):
    """
    Accepts either:
      - cadet_id + first_name + last_name
    """
    rows = []
    with open(csv_path, "r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV has no header row.")

        for r in reader:
            cadet_id = (r.get("cadet_id") or "").strip()
            if not cadet_id:
                continue

            unit = (r.get("unit") or DEFAULT_UNIT).strip()

            name = (r.get("name") or "").strip()
            if not name:
                first = (r.get("first_name") or "").strip()
                last = (r.get("last_name") or "").strip()
                if first and last:
                    name = f"{last}, {first}"
                else:
                    # fallback: keep something printable
                    name = (first or last or "").strip()

            rows.append({"cadet_id": cadet_id, "name": name, "unit": unit})
    return rows


def draw_label(c: canvas.Canvas, x: float, y_top: float, w: float, cadet_id: str, name: str, unit: str):
    padding = 2 * mm
    cursor_y = y_top - padding

    # Line 1: CADET ID
    c.setFont(FONT_BOLD, SIZE_ID)
    c.drawString(x + padding, cursor_y, f"CADET ID: {cadet_id}")
    cursor_y -= 4.5 * mm

    # Line 2: NAME
    c.setFont(FONT_BOLD, SIZE_NAME)
    c.drawString(x + padding, cursor_y, f"NAME: {name}")
    cursor_y -= 6 * mm

    # Barcode (Code39)
    bc = code39.Standard39(
        cadet_id.upper(),
        barHeight=BAR_HEIGHT,
        stop=1,        # include start/stop bars
        checksum=0,
        humanReadable=False,  # don't render text; we print it ourselves below
    )
    bc.barWidth = MODULE_WIDTH

    # Center barcode in label width
    bc_x = x + (w - bc.width) / 2
    bc_y = cursor_y - BAR_HEIGHT
    bc.drawOn(c, bc_x, bc_y)

    cursor_y = bc_y - 3.5 * mm


    c.setFont(FONT_REG, SIZE_BAR_TEXT)  
    c.drawCentredString(x + w / 2, cursor_y, cadet_id.upper())
    cursor_y -= 4.5 * mm

    # Unit line
    c.setFont(FONT_REG, SIZE_UNIT)
    c.drawCentredString(x + w / 2, cursor_y, unit)


def make_pdf(csv_path: str, out_pdf: str):
    cadets = read_cadets(csv_path)
    if not cadets:
        raise ValueError("No cadets found in CSV (check headers and data).")

    c = canvas.Canvas(out_pdf, pagesize=PAGE_SIZE)
    page_w, page_h = PAGE_SIZE

    col_w = LABEL_W
    pitch_y = LABEL_H + ROW_GAP
    rows_per_page = ROWS             # force 7 rows
    if rows_per_page < 1:
        raise ValueError("LABEL_H/ROW_GAP too large to fit even one row on the page.")

    idx = 0
    while idx < len(cadets):
        for r in range(rows_per_page):
            y_top = page_h - MARGIN_Y - r * pitch_y
            for col in range(COLUMNS):
                if idx >= len(cadets):
                    break
                x = MARGIN_X + col * (LABEL_W + COL_GAP)
                cadet = cadets[idx]
                draw_label(c, x, y_top, LABEL_W, cadet["cadet_id"], cadet["name"], cadet["unit"])
                idx += 1

            if idx >= len(cadets):
                break

        if idx < len(cadets):
            c.showPage()

    c.save()
    print(f"Created: {out_pdf}")


if __name__ == "__main__":
    
    import sys

    if len(sys.argv) < 3:
        print("Usage: python 3sqnbarcodes.py <barcodes.csv> <barcodes.pdf>")
        raise SystemExit(2)

    make_pdf(sys.argv[1], sys.argv[2])