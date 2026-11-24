<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [Charts and insert tools](charts-and-insert-tools.md) · Next: [How scoring works](../scoring.md)<!-- /nav:top -->

# Page layout and printing

**In one line:** you control how the sheet looks on paper or as a PDF: orientation, margins, print area, page breaks, scaling, headers and footers, and titles that repeat on every page.

This is part of "changing the overall appearance of the spreadsheet" from SHL's Normal User description. Many candidates skip it because they rarely print. That is exactly why these tasks lose marks: they are easy once you know the Page Layout tab, and confusing if you have never opened it.

## What it measures

- whether you can make a sheet print the way a manager would expect, on the right number of pages
- whether you know which settings are on the Page Layout tab, which are in the Page Setup dialog and which are on the print screen
- whether you can add page numbers and repeating headings

## How the questions look

An instruction such as "Change the orientation to landscape", "Set the print area to A1:F20" or "Repeat row 1 at the top of each printed page." Some tasks need the Page Setup dialog, which you open with the small arrow in the corner of the Page Setup group, or from Print Titles.

## A method that works

1. **Go to the Page Layout tab first.** Page Setup (Margins, Orientation, Size, Print Area, Breaks, Background, Print Titles), Scale to Fit and Sheet Options cover almost every task.
2. **Select the range before Set Print Area or Insert Page Break.** Both act on the selection.
3. **For anything the buttons do not show, open the Page Setup dialog.** It has four tabs: Page, Margins, Header/Footer and Sheet. Centering on the page is on Margins. Print titles and gridlines are on Sheet.
4. **For headers and footers, use Insert > Text > Header & Footer,** which switches to Page Layout view and shows the Header & Footer tab with Page Number, Number of Pages, Current Date and more.
5. **Check with Print Preview** (File > Print) if the task is about pages.

## Traps that cost points

- **Print Titles is not Freeze Panes.** Print Titles repeats rows on printed pages; Freeze Panes keeps rows on screen.
- **Rows to repeat at top uses a row reference,** such as `$1:$1` for row 1, not a cell like A1.
- **Fit to one page wide is not fit to one page.** Scale to Fit Width: 1 page keeps every column on one page width and lets the rows run onto more pages. Setting Height to 1 page as well can shrink the text a long way.
- **A page break goes above the selected row** and to the left of the selected column.
- **Sheet backgrounds do not print.** Page Layout > Background shows a picture on screen only.
- **Gridlines do not print by default.** Tick Page Layout > Sheet Options > Gridlines > Print.

## Timing

Most page layout tasks are one or two clicks: 20 to 40 seconds. Dialog tasks (print titles, centering) take about a minute. These are some of the cheapest marks on the test.

## Practice items

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test.

**Item 1.** The task: "Print the sheet sideways, wider than it is tall." Which command?

- A. Page Layout > Page Setup > Size > Legal
- B. Page Layout > Page Setup > Orientation > Landscape
- C. Home > Alignment > Orientation > Rotate Text Up
- D. View > Workbook Views > Page Layout

**Item 2.** The task: "Make only A1:F20 print from this sheet." After selecting A1:F20, which command?

- A. Home > Cells > Format > Hide & Unhide > Hide Rows
- B. Page Layout > Page Setup > Print Titles
- C. Page Layout > Page Setup > Breaks > Insert Page Break
- D. Page Layout > Page Setup > Print Area > Set Print Area

**Item 3.** A long list prints on eight pages. The task: "Make the header row 1 print at the top of every page." Which route?

- A. Page Layout > Page Setup > Print Titles; Rows to repeat at top: `$1:$1`
- B. Insert > Text > Header & Footer, and type the headings in the header
- C. View > Window > Freeze Panes > Freeze Top Row
- D. Page Layout > Sheet Options > Headings > Print

**Item 4.** A sheet is two columns too wide to print on one page width. The task: "Fit all the columns on one page width, and let the rows run onto as many pages as needed." Which setting?

- A. Page Layout > Page Setup > Margins > Wide
- B. Page Layout > Scale to Fit; Width: 1 page; Height: 1 page
- C. Page Layout > Page Setup > Size > A5
- D. Page Layout > Scale to Fit; Width: 1 page; Height: Automatic

**Item 5.** The task: "Add page numbers in the footer." Which route?

- A. Insert > Text > Header & Footer, click in the footer, then Header & Footer > Header & Footer Elements > Page Number
- B. Insert > Symbols > Symbol, then choose the number sign
- C. Page Layout > Page Setup > Breaks
- D. Formulas > Function Library > Math & Trig > ROW

**Item 6.** The task: "Start a new printed page at row 21." Which selection, followed by Page Layout > Page Setup > Breaks > Insert Page Break, does this?

- A. Select row 20
- B. Select row 22
- C. Select row 21
- D. Select cell B21

**Item 7.** The task: "Make the gridlines appear on the printout." Which setting?

- A. Page Layout > Sheet Options > Gridlines > Print
- B. Page Layout > Page Setup > Background
- C. View > Show > Gridlines
- D. Home > Font > Borders > All Borders

**Item 8.** The task: "Center the printed table horizontally on the page." Which route?

- A. Page Layout > Page Setup > Margins > Narrow
- B. Page Layout > Arrange > Align > Align Center
- C. Page Setup dialog > Margins tab > Center on page > Horizontally
- D. Home > Alignment > Center

**Item 9.** The task: "Use the Narrow margin preset." Which command?

- A. View > Zoom > 90%
- B. Page Layout > Page Setup > Margins > Narrow
- C. Home > Cells > Format > Column Width
- D. Page Layout > Scale to Fit > Scale: 90%

**Item 10.** A picture added with Page Layout > Page Setup > Background shows behind the cells on screen. What happens when you print the sheet?

- A. The picture prints behind the data
- B. The picture does not print
- C. The picture prints on its own page
- D. Only the part of the picture inside the print area prints

<details>
<summary>Answers and explanations, items 1 to 10</summary>

**Item 1: B.** Landscape turns the page sideways. *Why not C:* that rotates the text inside cells, not the page. *Why not D:* Page Layout view shows pages on screen but does not change orientation.

**Item 2: D.** Set Print Area tells Excel to print only the selected range. *Why not C:* a page break splits pages but still prints everything. *Why not A:* hiding rows would not limit the columns.

**Item 3: A.** Print Titles opens the Sheet tab of Page Setup, where Rows to repeat at top takes `$1:$1` (click row 1 to fill it in). *Why not C:* Freeze Panes affects the screen only. *Why not B:* typed text in the header would not line up with the columns.

**Item 4: D.** Width 1 page squeezes the columns onto one page width, and Automatic height lets the rows flow over as many pages as they need. *Why not B:* forcing height to 1 page as well would shrink an eight-page list onto one page, which is not what the task asked.

**Item 5: A.** Header & Footer opens the header and footer areas, and the Page Number element inserts the code `&[Page]`, which prints the right number on each page. *Why not B:* a symbol is fixed text and would not count pages.

**Item 6: C.** A horizontal page break goes above the selected row, so selecting row 21 makes row 21 the first row of the new page. *Why not A:* row 20 would start the new page one row early. *Why not D:* selecting B21 would add a horizontal break above row 21 and a vertical break left of column B.

**Item 7: A.** Gridlines > Print adds the gridlines to the printout. *Why not C:* View > Gridlines is on-screen only. *Why not D:* borders do print, but they change the cell formatting, which the task did not ask for.

**Item 8: C.** Centering on the page lives in the Margins tab of the Page Setup dialog. *Why not D:* that centers text inside each cell. *Why not B:* Align works on shapes and pictures, not on the printed table.

**Item 9: B.** Margins > Narrow applies the preset margins in one click. *Why not D:* scaling shrinks the content; it does not change margins.

**Item 10: B.** A sheet background is for display only and does not print. To print a picture behind data, people use a picture in the header instead. *Why not A:* that is the common assumption, and the reason this question appears.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer | B | D | A | D | A | C | A | C | B | B |

- **9 to 10:** these are free marks for you on test day.
- **6 to 8:** the usual misses are Print Titles versus Freeze Panes and where centering lives. Open the Page Setup dialog once and read all four tabs.
- **5 or fewer:** set up a two-page printout in Excel, then do each item and check the result in File > Print.

## Next step

Page layout tasks reward knowing exactly where each button is. Practise them in a timed run with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [Charts and insert tools](charts-and-insert-tools.md) | Next: [How scoring works](../scoring.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
