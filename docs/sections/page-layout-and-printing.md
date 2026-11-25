<!-- nav:top -->
[Contents](../../README.md#contents) · Previous: [Charts and insert tools](charts-and-insert-tools.md) · Next: [How scoring works](../scoring.md)
<!-- /nav:top -->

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

These 2 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test.

**Item 1.** A long list prints on eight pages. The task: "Make the header row 1 print at the top of every page." Which route?

- A. Page Layout > Page Setup > Print Titles; Rows to repeat at top: `$1:$1`
- B. Insert > Text > Header & Footer, and type the headings in the header
- C. View > Window > Freeze Panes > Freeze Top Row
- D. Page Layout > Sheet Options > Headings > Print

**Item 2.** A sheet is two columns too wide to print on one page width. The task: "Fit all the columns on one page width, and let the rows run onto as many pages as needed." Which setting?

- A. Page Layout > Page Setup > Margins > Wide
- B. Page Layout > Scale to Fit; Width: 1 page; Height: 1 page
- C. Page Layout > Page Setup > Size > A5
- D. Page Layout > Scale to Fit; Width: 1 page; Height: Automatic

<details>
<summary>Answers and explanations, items 1 and 2</summary>

**Item 1: A.** Print Titles opens the Sheet tab of Page Setup, where Rows to repeat at top takes `$1:$1` (click row 1 to fill it in). *Why not C:* Freeze Panes affects the screen only. *Why not B:* typed text in the header would not line up with the columns.

**Item 2: D.** Width 1 page squeezes the columns onto one page width, and Automatic height lets the rows flow over as many pages as they need. *Why not B:* forcing height to 1 page as well would shrink an eight-page list onto one page, which is not what the task asked.

</details>

Want more? The [free timed Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) has a full 30-question run with real spreadsheet grids, every answer explained.

## Score yourself

| Item | 1 | 2 |
|---|---|---|
| Answer | A | D |

- **2 of 2:** these are free marks for you on test day.
- **1 of 2:** the usual misses are Print Titles versus Freeze Panes and where centering lives. Open the Page Setup dialog once and read all four tabs.
- **0 of 2:** set up a two-page printout in Excel, then do each item and check the result in File > Print.

## Next step

Page layout tasks reward knowing exactly where each button is. Practise them in a timed run with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->
← Previous: [Charts and insert tools](charts-and-insert-tools.md) | Next: [How scoring works](../scoring.md) → | [Back to contents](../../README.md#contents)
<!-- /nav:bottom -->
