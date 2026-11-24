"""Check every formula result used in the practice items with a spreadsheet engine.

Builds the practice sheets in an .xlsx file with openpyxl, then calculates them with
the `formulas` library (an Excel formula engine for Python) and compares each result
with the answer key used in the notes.

    python3 -m venv .venv && .venv/bin/pip install formulas openpyxl
    .venv/bin/python tools/check_formulas.py

XLOOKUP is newer than the engine supports, so that one item is checked with an
equivalent INDEX/MATCH formula, which returns the same result for an exact match.
"""
import os
import tempfile

import formulas
import openpyxl

# Sheet layout used across the notes.
UNITS = {"A1": "Units", "A2": 12, "A3": 7, "A4": 0, "A6": "none", "A7": 21}  # A5 is blank
STOCK = [("Code", "Item", "Stock"), ("P10", "Pens", 40), ("P20", "Paper", 15),
         ("P30", "Folders", 0), ("P40", "Stapler", 8), ("P50", "Tape", 22)]
SALES = [("Region", "Sales"), ("North", 120), ("South", 80), ("North", 45),
         ("East", 60), ("South", 30), ("North", 15)]
DIAG = {"H1": "Score", "H2": 4, "H3": 9, "H4": "x", "H5": 5}

# (label, formula, expected)
CHECKS = [
    # Formulas and functions
    ("formulas 1", "=SUM(A2:A7)", 40),
    ("formulas 2", "=AVERAGE(A2:A7)", 10),
    ("formulas 3", "=COUNTA(A2:A7)", 5),
    ("formulas 3b", "=COUNT(A2:A7)", 4),
    ("formulas 6", "=2+3*4^2", 50),
    ("formulas 7", "=ROUNDDOWN(7.456,1)", 7.4),
    ("formulas 7b", "=ROUND(7.456,1)", 7.5),
    ("formulas 8", '=IF(A2>=12,"Pass","Review")', "Pass"),
    ("formulas 9", "=A2/A5", "#DIV/0!"),
    ("formulas 10", "=MAX(A2:A7)-MIN(A2:A7)", 21),
    ("formulas 11", '=COUNTIF(A2:A7,">5")', 3),
    # Lookups and logic
    ("lookups 1", '=VLOOKUP("P30",D2:F6,3,FALSE)', 0),
    ("lookups 2", '=VLOOKUP("P35",D2:F6,2,FALSE)', "#N/A"),
    ("lookups 3", '=IFERROR(VLOOKUP("P35",D2:F6,2,FALSE),"Not found")', "Not found"),
    ("lookups 4", "=INDEX(E2:E6,MATCH(22,F2:F6,0))", "Tape"),
    ("lookups 5 (XLOOKUP equivalent)", '=INDEX(D2:D6,MATCH("Paper",E2:E6,0))', "P20"),
    ("lookups 6", '=SUMIF(F2:F6,">10")', 77),
    ("lookups 7", '=COUNTIFS(F2:F6,">0",F2:F6,"<20")', 2),
    ("lookups 8", '=IF(AND(F4=0,D4="P30"),"Reorder","OK")', "Reorder"),
    ("lookups 9", '=IF(OR(F5>10,F6>10),"Yes","No")', "Yes"),
    ("lookups 10", '=VLOOKUP("P35",D2:F6,2,TRUE)', "Folders"),
    ("lookups 11", '=IF(G2>=90,"A",IF(G2>=75,"B","C"))', "B"),
    # Data tools (PivotTable totals checked with SUMIF / COUNTIF)
    ("data 8 North sum", '=SUMIF(J2:J7,"North",K2:K7)', 180),
    ("data 8 South sum", '=SUMIF(J2:J7,"South",K2:K7)', 110),
    ("data 8 East sum", '=SUMIF(J2:J7,"East",K2:K7)', 60),
    ("data 8 North count", '=COUNTIF(J2:J7,"North")', 3),
    ("data 8 grand total", "=SUM(K2:K7)", 350),
    # Diagnostic
    ("diag C1", "=AVERAGE(H2:H5)", 6),
    ("diag C2", '=COUNTIF(H2:H5,"<6")', 2),
    ("diag C3", "=10-2*3", 4),
    ("diag D1", '=VLOOKUP("P40",D2:F6,2,FALSE)', "Stapler"),
    ("diag D2", "=INDEX(F2:F6,2)", 15),
    ("diag D3", '=SUMIF(F2:F6,"<10")', 8),
    ("diag E3", '=SUMIF(J2:J7,"South",K2:K7)', 110),
]


def build(path):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    for ref, v in {**UNITS, **DIAG}.items():
        ws[ref] = v
    for r, row in enumerate(STOCK, start=1):
        for c, v in enumerate(row):
            ws.cell(row=r, column=4 + c, value=v)  # D, E, F
    ws["G1"], ws["G2"] = "Mark", 75
    for r, row in enumerate(SALES, start=1):
        ws.cell(row=r, column=10, value=row[0])  # J
        ws.cell(row=r, column=11, value=row[1])  # K
    for i, (_, f, _) in enumerate(CHECKS, start=1):
        ws.cell(row=i, column=26, value=f)  # Z
    wb.save(path)


def norm(v):
    try:
        v = v.tolist()
    except AttributeError:
        pass
    while isinstance(v, list):
        v = v[0]
    s = str(v)
    if s.startswith("#"):
        return s
    try:
        return round(float(v), 6)
    except (TypeError, ValueError):
        return s


def main():
    d = tempfile.mkdtemp()
    path = os.path.join(d, "practice.xlsx")
    build(path)
    sol = formulas.ExcelModel().loads(path).finish().calculate()
    by_cell = {k.split("!")[-1].upper(): v for k, v in sol.items()}
    bad = 0
    for i, (label, f, want) in enumerate(CHECKS, start=1):
        got = norm(by_cell.get(f"Z{i}").value)
        w = want if isinstance(want, str) else round(float(want), 6)
        ok = got == w
        bad += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {label:32} {f:55} -> {got!r} (key {want!r})")
    print(f"\n{len(CHECKS) - bad}/{len(CHECKS)} formula results match the answer key")
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
