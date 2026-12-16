"""
SAMPLE REBUILD: parse attendee records out of event app screens.

This is a clean rebuild for the portfolio, written in December 2026. It is not
the original code from the Hannover Messe project, which I no longer have.

What it does:
  1. Reads each screen capture of an attendee list (PNG).
  2. Turns the screen into text. If Tesseract OCR is installed it reads the
     image. If not, it uses a matching .txt file from the OCR text folder.
  3. Groups the lines into records of name, title, company and country.
  4. Removes duplicates and writes a CSV.
  5. Optionally adds a simple persona flag so reps can sort the list.

Usage:
    python src/parse_screens.py sample/screens --ocr-text sample/ocr_text --out sample/sample-attendees-output.csv
"""
import argparse
import csv
import glob
import os
import re
import shutil
import subprocess

HEADER_MARKERS = ("SAMPLE EVENT APP", "Sample screen")

# Illustrative persona rules for the portfolio. Replace with the real targeting
# rules if the original list was filtered or flagged.
PERSONA_RULES = [
    ("technical gatekeeper", re.compile(r"engineer|architect|developer|technolog|cto|platform|firmware|iot", re.I)),
    ("executive", re.compile(r"\b(ceo|coo|president|chief|vp|vice president|director|head)\b", re.I)),
]


def screen_to_text(png_path, ocr_dir):
    if shutil.which("tesseract"):
        out = subprocess.run(["tesseract", png_path, "-", "--psm", "6"], capture_output=True, text=True, check=True)
        return out.stdout, "tesseract"
    stem = os.path.splitext(os.path.basename(png_path))[0]
    txt = os.path.join(ocr_dir, stem + ".txt") if ocr_dir else None
    if txt and os.path.exists(txt):
        with open(txt, encoding="utf-8") as f:
            return f.read(), "saved OCR text"
    raise SystemExit(f"No OCR available for {png_path}. Install Tesseract or provide {stem}.txt")


def clean_lines(text):
    lines = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or any(m.lower() in line.lower() for m in HEADER_MARKERS):
            continue
        lines.append(line)
    return lines


def lines_to_records(lines, source):
    """Each attendee card shows four lines in order: name, title, company, country."""
    records = []
    for i in range(0, len(lines) - 3, 4):
        name, title, company, country = lines[i:i + 4]
        records.append({
            "name": name,
            "title": title,
            "company": company,
            "country": country,
            "source_screen": source,
        })
    leftover = len(lines) % 4
    return records, leftover


def persona(title):
    for label, rx in PERSONA_RULES:
        if rx.search(title):
            return label
    return "other"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("screens_dir")
    p.add_argument("--ocr-text", default=None)
    p.add_argument("--out", default="attendees.csv")
    p.add_argument("--flag-personas", action="store_true", help="add an illustrative persona column")
    a = p.parse_args()

    seen = set()
    rows = []
    for png in sorted(glob.glob(os.path.join(a.screens_dir, "*.png"))):
        text, how = screen_to_text(png, a.ocr_text)
        recs, leftover = lines_to_records(clean_lines(text), os.path.basename(png))
        note = f", {leftover} unparsed line(s)" if leftover else ""
        print(f"{os.path.basename(png)}: {len(recs)} records via {how}{note}")
        for r in recs:
            key = (r["name"].lower(), r["company"].lower())
            if key in seen:
                continue
            seen.add(key)
            if a.flag_personas:
                r["persona_flag"] = persona(r["title"])
            rows.append(r)

    fields = ["name", "title", "company", "country", "source_screen"] + (["persona_flag"] if a.flag_personas else [])
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} unique attendees to {a.out}")


if __name__ == "__main__":
    main()
