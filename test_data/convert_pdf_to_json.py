#!/usr/bin/env python3
"""
Simple PDF -> JSON test-case extractor.
Usage:
  python convert_pdf_to_json.py "B2B - test cases.pdf"

This script extracts text from the PDF using pdfplumber and attempts to group
content into test cases. It's a heuristic-based extractor and may need manual
adjustments depending on the PDF structure.

Output: overwrites `page_tests.json` (creates `page_tests.json.bak` first) with
an array/object of tests. Also writes `converted_raw.txt` for inspection.
"""
import sys
import os
import re
import json
import argparse

try:
    import pdfplumber
except Exception:
    print("pdfplumber not installed. Install with: pip install pdfplumber")
    raise

PDF_ID_RE = re.compile(r"(TC_[A-Z]+_\d{3})")


def extract_text(pdf_path):
    texts = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            txt = page.extract_text()
            if txt:
                texts.append(txt)
    return "\n\n".join(texts)


def split_by_test_id(text):
    # Find all occurrences of test ids and split the text accordingly
    parts = []
    matches = list(PDF_ID_RE.finditer(text))
    if not matches:
        return None
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        parts.append(text[start:end].strip())
    return parts


def parse_block(block):
    # Extract id
    m = PDF_ID_RE.search(block)
    test_id = m.group(1) if m else None
    # Heuristics: first line after id is likely title/description
    lines = [l.strip() for l in block.splitlines() if l.strip()]
    desc = ""
    steps = []
    test_data = {}
    expected = ""

    # remove leading line with test id
    if lines and test_id and lines[0].startswith(test_id):
        lines = lines[1:]

    if lines:
        desc = lines[0]
        rest = lines[1:]
    else:
        rest = []

    # Try to find 'Steps' or numbered lines
    step_lines = []
    for l in rest:
        # lines that start with digits or dash may indicate steps
        if re.match(r"^\d+\.|^-|^•", l) or re.match(r"^(ال|Step|Steps|Steps:)", l):
            step_lines.append(re.sub(r"^\d+\.|^-|^•", "", l).strip())
        else:
            # if line contains verbs in Arabic like الانتقال, التحقق, النقر
            if any(kw in l for kw in ["الانتقال", "التحقق", "النقر", "إدخال", "تفعيل", "الموافقة", "التحقق من"]):
                step_lines.append(l)
            else:
                # try to detect expected result markers
                if "التحقق" in l or "نتيجة" in l or "expected" in l.lower():
                    expected = l
                else:
                    # accumulate as additional notes
                    pass

    if not step_lines:
        # fallback: try to split rest by sentences
        for l in rest:
            step_lines.append(l)

    # map into structured steps
    steps = []
    for s in step_lines:
        steps.append({"action": "step", "description": s})

    return {
        "test_id": test_id or "",
        "description": desc,
        "steps": steps,
        "expected_result": expected,
        "test_data": test_data,
        "severity": "normal",
        "priority": "medium"
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="PDF file path to convert")
    parser.add_argument("--out", default="page_tests.json", help="Output json file (relative to test_data)")
    args = parser.parse_args()

    pdf_path = args.pdf
    if not os.path.isabs(pdf_path):
        pdf_path = os.path.abspath(pdf_path)

    if not os.path.exists(pdf_path):
        print(f"PDF not found: {pdf_path}")
        sys.exit(1)

    print(f"Extracting text from {pdf_path}...")
    text = extract_text(pdf_path)
    raw_out = os.path.join(os.path.dirname(pdf_path), "converted_raw.txt")
    with open(raw_out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote raw extracted text to {raw_out}")

    parts = split_by_test_id(text)
    tests = None
    if parts:
        tests = [parse_block(p) for p in parts]
    else:
        # fallback: split by double newlines and create generic tests
        blocks = [b.strip() for b in text.split('\n\n') if b.strip()]
        tests = [
            {
                "test_id": f"TC_AUTO_{i+1:03d}",
                "description": (b.splitlines()[0] if b.splitlines() else ""),
                "steps": [{"action":"step","description":l} for l in b.splitlines()[1:]],
                "expected_result": "",
                "test_data": {},
                "severity": "normal",
                "priority": "medium"
            }
            for i, b in enumerate(blocks)
        ]

    # Load existing page_tests.json if exists to preserve structure
    cwd = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(cwd, args.out)

    # backup existing file
    if os.path.exists(out_path):
        bak = out_path + ".bak"
        print(f"Backing up existing {out_path} to {bak}")
        os.replace(out_path, bak)

    # Create a JSON structure: put tests under a top-level 'AutoConverted' key
    result = {"AutoConverted": {"FromPDF": {"positive": tests}}}

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(tests)} converted tests to {out_path}")
    print("Done.")


if __name__ == '__main__':
    main()
