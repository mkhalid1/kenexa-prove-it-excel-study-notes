<!-- nav:top -->[Contents](../README.md#contents) · Previous: [The Kenexa Prove It Excel test explained](test-overview.md) · Next: [Formatting and editing](sections/formatting-and-editing.md)<!-- /nav:top -->

# 15-minute diagnostic

Twenty-one quick items, three from each of the seven skill areas. Set a timer for 15 minutes, answer every item without opening Excel, then check your answers part by part. The result tells you which section guide to open first.

These items are original, written for these notes, and different from the items in the section guides. Ribbon paths are for Excel for Microsoft 365 and Excel 2016 or later on Windows.

Parts C and D use this sheet. H4 holds the text "x".

| | D | E | F | G | H |
|---|---|---|---|---|---|
| **1** | Code | Item | Stock | | Score |
| **2** | P10 | Pens | 40 | | 4 |
| **3** | P20 | Paper | 15 | | 9 |
| **4** | P30 | Folders | 0 | | x |
| **5** | P40 | Stapler | 8 | | 5 |
| **6** | P50 | Tape | 22 | | |

## Part A: Formatting and editing

**A1.** The task: "Make the text in B1:F1 bold." After selecting B1:F1, which command?

- A. Home > Alignment > Merge & Center
- B. Home > Number > Text
- C. Home > Styles > Cell Styles > Heading 4, then nothing else
- D. Home > Font > Bold

**A2.** C2:C9 hold amounts such as 1250. The task: "Show C2:C9 with a thousands separator and two decimal places, without a currency symbol." Which command does this in one click?

- A. Home > Number > Number Format > Short Date
- B. Home > Number > Decrease Decimal
- C. Home > Number > Percent Style
- D. Home > Number > Comma Style

**A3.** The task: "Delete the contents of A2:A8 but keep their formatting." Which action?

- A. Select A2:A8 and press Delete
- B. Home > Editing > Clear > Clear Formats
- C. Home > Cells > Delete > Delete Sheet Rows
- D. Home > Editing > Clear > Clear All

<details>
<summary>Answers, part A</summary>

**A1: D.** Bold (Ctrl+B) applies bold to the selection. A cell style changes several settings at once, not just bold.

**A2: D.** Comma Style adds a thousands separator and two decimals with no currency symbol: 1,250.00.

**A3: A.** Delete (or Clear Contents) removes the values and keeps the formatting. Clear Formats does the opposite, and deleting rows removes the rows themselves.

</details>

## Part B: Workbook and sheet commands

**B1.** The task: "Make column C exactly wide enough for its longest entry." Which command?

- A. Home > Alignment > Wrap Text
- B. View > Zoom > Zoom to Selection
- C. Home > Cells > Format > AutoFit Column Width
- D. Home > Cells > Format > Default Width

**B2.** The task: "Delete the sheet named Old." Which route?

- A. Select all cells on Old and press Delete
- B. Review > Protect > Protect Workbook
- C. Right-click the Old tab > Hide
- D. Right-click the Old tab > Delete, then confirm

**B3.** The task: "Give the sheet tab Summary a green colour." Which route?

- A. Home > Font > Fill Color > Green
- B. Right-click the Summary tab > Tab Color > Green
- C. Home > Styles > Cell Styles > Good
- D. Page Layout > Themes > Colors > Green

<details>
<summary>Answers, part B</summary>

**B1: C.** AutoFit Column Width (or double-clicking the right edge of the column heading) sizes the column to its longest entry.

**B2: D.** Delete removes the sheet after a warning. Hide keeps it, and clearing cells keeps an empty sheet.

**B3: B.** Tab Color is on the tab's right-click menu, and also under Home > Cells > Format. Fill Color colours cells, not tabs.

</details>

## Part C: Formulas and functions

**C1.** What does `=AVERAGE(H2:H5)` return?

- A. 6
- B. #VALUE!
- C. 18
- D. 4.5

**C2.** What does `=COUNTIF(H2:H5,"<6")` return?

- A. 1
- B. 3
- C. 2
- D. 9

**C3.** What does `=10-2*3` return?

- A. 16
- B. 4
- C. 24
- D. 2

<details>
<summary>Answers, part C</summary>

**C1: A.** AVERAGE ignores the text "x" and averages 4, 9 and 5: 18 / 3 = 6.

**C2: C.** The numbers below 6 are 4 and 5, so the count is 2. The text is ignored.

**C3: B.** Multiplication first: 2 × 3 = 6, then 10 − 6 = 4.

</details>

## Part D: Lookups and logic

**D1.** What does `=VLOOKUP("P40",D2:F6,2,FALSE)` return?

- A. P40
- B. #N/A
- C. Stapler
- D. 8

**D2.** What does `=INDEX(F2:F6,2)` return?

- A. 2
- B. 40
- C. Paper
- D. 15

**D3.** What does `=SUMIF(F2:F6,"<10")` return?

- A. 8
- B. 23
- C. 2
- D. 85

<details>
<summary>Answers, part D</summary>

**D1: C.** P40 is found, and column 2 of D:F is Item, so the result is Stapler. Column 3 would give 8.

**D2: D.** INDEX returns the second value of F2:F6, which is 15.

**D3: A.** The values below 10 are 0 and 8, which add up to 8. The count of them would be 2.

</details>

## Part E: Data tools and PivotTables

**E1.** The task: "Turn on the filter arrows in the header row of the list." With a cell in the list selected, which command?

- A. Data > Sort & Filter > Filter
- B. Home > Styles > Conditional Formatting
- C. Data > Data Tools > Data Validation
- D. View > Window > Freeze Panes

**E2.** The task: "Make C2:C40 offer a drop-down list of Yes and No." After selecting C2:C40, which setting?

- A. Data > Sort & Filter > Advanced
- B. Data > Data Tools > Data Validation; Allow: List; Source: Yes,No
- C. Insert > Tables > Table
- D. Home > Styles > Format as Table

**E3.** A PivotTable is built on this list with Region in Rows and Sum of Sales in Values. What does it show for South?

| | J | K |
|---|---|---|
| **1** | Region | Sales |
| **2** | North | 120 |
| **3** | South | 80 |
| **4** | North | 45 |
| **5** | East | 60 |
| **6** | South | 30 |
| **7** | North | 15 |

- A. 80
- B. 110
- C. 350
- D. 2

<details>
<summary>Answers, part E</summary>

**E1: A.** Filter adds a drop-down arrow to each header (Ctrl+Shift+L does the same).

**E2: B.** Data Validation with Allow: List and the source Yes,No creates an in-cell drop-down.

**E3: B.** The South rows are 80 and 30, which total 110.

</details>

## Part F: Charts and insert tools

**F1.** Which chart type is best for comparing the sales of six products in one month?

- A. Line
- B. Pie with six series
- C. Scatter
- D. Clustered column

**F2.** A chart is on the sheet but you cannot see the Chart Design tab. Why?

- A. Chart Design only exists in Excel 2010
- B. The sheet is protected, always
- C. The chart is not selected
- D. Charts can only be edited from the Data tab

**F3.** The task: "Insert a picture from your computer into the sheet." Which group of the Insert tab holds the command?

- A. Links
- B. Illustrations
- C. Sparklines
- D. Symbols

<details>
<summary>Answers, part F</summary>

**F1: D.** Column charts compare separate categories side by side. Lines are for trends over time.

**F2: C.** The chart tabs appear only while the chart is selected. Click the chart.

**F3: B.** Pictures sit in the Illustrations group, with Shapes, Icons and SmartArt.

</details>

## Part G: Page layout and printing

**G1.** The task: "Print the sheet on A4 paper." Which command?

- A. Page Layout > Page Setup > Size > A4
- B. Page Layout > Scale to Fit > Scale: 100%
- C. View > Workbook Views > Page Layout
- D. Page Layout > Page Setup > Orientation > Portrait

**G2.** Someone set a print area of A1:D20 on this sheet earlier. The task: "Remove the print area so the whole sheet prints again." Which command?

- A. Page Layout > Page Setup > Print Area > Clear Print Area
- B. Page Layout > Page Setup > Print Titles
- C. Page Layout > Page Setup > Breaks > Reset All Page Breaks
- D. Home > Editing > Clear > Clear All

**G3.** Which view shows blue lines where each printed page starts and ends, so you can drag them?

- A. View > Show > Gridlines
- B. View > Window > Split
- C. View > Workbook Views > Page Break Preview
- D. View > Workbook Views > Normal

<details>
<summary>Answers, part G</summary>

**G1: A.** Paper size is under Page Layout > Size. Orientation and scale are separate settings.

**G2: A.** Clear Print Area removes the print area. Reset All Page Breaks removes manual breaks but keeps the print area.

**G3: C.** Page Break Preview shows page boundaries as blue lines that you can drag.

</details>

## What your result means

Count your score for each part out of 3.

| Score in a part | What to do |
|---|---|
| 3 | Fine for now. Keep it fresh with the timed runs in your study plan. |
| 2 | Read that section's method and traps, then do its 10 practice items. |
| 0 or 1 | Start here. Do the whole section guide, then repeat its items in a real copy of Excel. |

Start with the part where you scored lowest. If two parts tie, start with Formatting and editing or Formulas and functions, because the Normal User test is built around them.

Then pick a [study plan](study-plans.md). If you want a full timed run with real spreadsheet grids, try the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel).

---

<!-- nav:bottom -->← Previous: [The Kenexa Prove It Excel test explained](test-overview.md) | Next: [Formatting and editing](sections/formatting-and-editing.md) → | [Back to contents](../README.md#contents)<!-- /nav:bottom -->
