<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [15-minute diagnostic](../diagnostic.md) · Next: [Workbook and sheet commands](workbook-and-sheet-commands.md)<!-- /nav:top -->

# Formatting and editing

**In one line:** you change how cells look (numbers, fonts, fills, borders, alignment) and edit what is in them, without breaking the data underneath.

This is the heart of the Normal User test. SHL's own description of the Normal User test names "the most commonly used commands for formatting cells" and "changing the overall appearance of the spreadsheet" as core topics. Expect more tasks here than anywhere else.

## What it measures

Whether you know the difference between what a cell **contains** and how it is **displayed**, and whether you can reach the right formatting command quickly. The tasks look simple. What they really check is precision:

- applying a format to exactly the cells named, no more and no fewer
- choosing the command that does the whole job (Clear Formats, not Delete)
- knowing which commands change the stored value and which only change the display

## How the questions look

The test shows a worksheet that looks like Excel, with column letters, row numbers and a ribbon. A short instruction sits above or below it, for example "Apply the Currency number format to cells B2:B9" or "Wrap the text in cell A4." You carry out the task in the simulated sheet. When you finish, the test moves on. There is no "check my answer" step.

In these notes, each item gives you the same instruction and asks which action completes it, or what the sheet shows afterwards. That keeps the decision the same while letting you check yourself.

Sheets in the items are drawn like this:

| | A | B | C |
|---|---|---|---|
| **1** | Region | Q1 | Q2 |
| **2** | North | 1200 | 1350 |

The bold numbers on the left are row numbers. The letters across the top are columns.

## A method that works

1. **Read the cell range twice.** "B2:B9" is not "B1:B9". Most lost marks in formatting are the wrong range, not the wrong command.
2. **Select first, then act.** Click the first cell, Shift+click the last, then check the Name Box (left of the formula bar) shows what you meant.
3. **Name the ribbon tab before you move.** Almost every formatting command lives on the **Home** tab: Font, Alignment, Number, Styles, Cells and Editing groups.
4. **Use the dialog when the button is not exact.** If the instruction gives a specific detail, such as two decimal places or a particular date style, the Format Cells dialog (Home > Number > the small arrow in the corner of the group) usually gets it in one go.
5. **Stop when the instruction is met.** Extra formatting is not extra credit. Do exactly what was asked and move on.

## Traps that cost points

- **Delete is not Clear Formats.** Pressing Delete removes contents and leaves formatting. Clear Formats removes formatting and leaves contents.
- **Number formats do not change values.** A cell showing 26% may still hold 0.256. Calculations use the stored value.
- **Merge & Center loses data.** If more than one merged cell has text, only the top-left value survives.
- **##### is not an error.** It means the column is too narrow to show the number or date. Widen the column.
- **Center is not Merge & Center.** Center aligns text inside its own cell. Merge & Center joins the cells first.
- **Format Painter copies formats only.** It never copies values or formulas.
- **Paste copies everything.** If the task says "values only", you need Paste Special, or the Paste Values option.

## Timing

Formatting tasks are the fastest on the test once you know the ribbon. As guidance, aim for 30 to 60 seconds each, which banks time for the formula tasks. If you cannot find a command within about 20 seconds, think "which group would Microsoft put this in?" (Font, Alignment or Number), and open that group's dialog.

## Practice items

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. Ribbon paths are for Excel for Microsoft 365 and Excel 2016 or later on Windows.

**Item 1.** Cell B2 holds 0.256. The task: "Make B2 display 25.6%." Which action does this?

- A. Type 25.6 into B2, then apply Percent Style
- B. Home > Number > Percent Style, then Home > Number > Increase Decimal once
- C. Home > Number > Comma Style, then Increase Decimal once
- D. Home > Number > Percent Style only

**Item 2.** Cell A4 holds a long sentence that spills across columns B to E. The task: "Make all of the text in A4 visible inside A4, on several lines, without changing the column width." Which command?

- A. Home > Alignment > Orientation > Angle Counterclockwise
- B. Home > Cells > Format > AutoFit Column Width
- C. Home > Alignment > Merge & Center
- D. Home > Alignment > Wrap Text

**Item 3.** Cells B2:D10 have bold text, a yellow fill and borders. The task: "Remove all formatting from B2:D10 but keep the numbers." Which command?

- A. Home > Editing > Clear > Clear Formats
- B. Home > Editing > Clear > Clear All
- C. Select B2:D10 and press Delete
- D. Home > Editing > Clear > Clear Contents

**Item 4.** Cell A1 has the exact font, fill and border you want. The task: "Copy the formatting of A1 to A2:A5 without changing their text." Which is the most direct way?

- A. Select A1, click Home > Clipboard > Format Painter, then drag across A2:A5
- B. Select A2:A5 and apply Home > Styles > Cell Styles > Normal
- C. Select A1:A5 and click Home > Alignment > Merge & Center
- D. Copy A1, select A2:A5 and paste

**Item 5.** C2:C6 contain formulas. The task: "Copy C2:C6 and paste only the results into E2:E6, so that E2:E6 hold plain numbers." After copying C2:C6 and selecting E2, which paste option do you choose?

- A. Paste Special > Paste Link
- B. Paste (the default)
- C. Paste Special > Formats
- D. Paste Special > Values

**Item 6.** A staff list uses "Dept A" in 40 places across the sheet. The task: "Change every Dept A to Sales." Which command does this in one go?

- A. Home > Editing > Sort & Filter > Filter
- B. Home > Editing > Find & Select > Go To Special
- C. Home > Editing > Find & Select > Replace, then Replace All
- D. Home > Editing > Find & Select > Find

**Item 7.** A1 holds the title "Quarterly report". The task: "Merge A1:F1 and center the title across them." You select A1:F1. Which button?

- A. Home > Alignment > Center
- B. Home > Alignment > Merge & Center
- C. Home > Alignment > Increase Indent
- D. Home > Alignment > Middle Align

**Item 8.** After you apply a long date format, cell C3 shows `########`. What is the problem, and what fixes it?

- A. The column is too narrow; widen column C, for example with Home > Cells > Format > AutoFit Column Width
- B. The cell has a formula error; use Formulas > Formula Auditing > Error Checking
- C. The date is invalid; retype it
- D. The text is too long; apply Wrap Text

**Item 9.** Cell D2 holds the date 5 March 2026. You apply the custom number format `dd-mmm-yy`. What does D2 display?

- A. Mar-05-26
- B. 5-Mar-2026
- C. 05-Mar-26
- D. 05-03-26

**Item 10.** Cell E2 shows 1,234.50 because it has the number format `#,##0.00`. You select E2. What does the formula bar show?

- A. 1234.50
- B. 1234.5
- C. 1,234.50
- D. #,##0.00

<details>
<summary>Answers and explanations, items 1 to 10</summary>

**Item 1: B.** Percent Style multiplies the display by 100 and shows no decimals, so 0.256 first appears as 26%. One click of Increase Decimal shows one decimal place: 25.6%. *Why not D:* Percent Style alone rounds the display to 26%. *Why not A:* typing 25.6 and then applying Percent Style shows 2560%, because Excel treats the stored 25.6 as 2560 percent.

**Item 2: D.** Wrap Text keeps the column width and breaks the text onto extra lines, growing the row height to fit. *Why not C:* merging would make the text sit across several cells, and the task says inside A4. *Why not B:* AutoFit Column Width changes the width, which the task forbids.

**Item 3: A.** Clear Formats strips fonts, fills, borders and number formats and leaves every value in place. *Why not C:* Delete removes the contents and keeps the formatting, the exact opposite. *Why not B:* Clear All removes both.

**Item 4: A.** Format Painter copies only the formatting of the selected cell to whatever you drag across. *Why not D:* a normal paste copies the text from A1 as well, overwriting A2:A5. *Why not B:* the Normal style resets formatting; it does not copy A1's.

**Item 5: D.** Paste Special > Values pastes the calculated results as plain numbers, with no formulas behind them. *Why not B:* the default paste copies the formulas, which would then point to different cells. *Why not A:* Paste Link creates formulas that refer back to C2:C6, so E2:E6 would still hold formulas.

**Item 6: C.** Replace (Ctrl+H) finds every match and Replace All changes them in one action. *Why not D:* Find only locates matches; you would still have to retype each one.

**Item 7: B.** Merge & Center joins A1:F1 into one cell and centers the title across it. *Why not A:* Center centers the text inside A1 only, and the cells stay separate. *Why not D:* Middle Align is vertical alignment, top to bottom.

**Item 8: A.** A row of hash marks on a number or date means the value is fine but the column cannot show it at that width. AutoFit Column Width (or double-clicking the column border) widens it to fit. *Why not D:* Wrap Text does not help with numbers and dates; they are never broken across lines.

**Item 9: C.** `dd` is the day with a leading zero (05), `mmm` is the short month name (Mar) and `yy` is a two-digit year (26), joined by the hyphens you typed. *Why not D:* that would need `dd-mm-yy`. *Why not B:* that would need `d-mmm-yyyy`.

**Item 10: B.** The formula bar shows what the cell actually stores, and the stored value is 1234.5. The thousands separator and the second decimal place are display only. Any formula that uses E2 calculates with 1234.5. *Why not C:* that is what the cell shows, not what it holds. *Why not D:* the format code lives in the Format Cells dialog, never in the formula bar.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer | B | D | A | A | D | C | B | A | C | B |

- **9 to 10:** formatting is a strength. Keep it fast and move your study time to formulas.
- **6 to 8:** reread the traps list. The usual misses are Delete versus Clear Formats and display versus stored value.
- **5 or fewer:** open Excel and do each item for real, then say out loud which Home group each command lives in. Ten minutes of this fixes most of it.

## Next step

Formatting tasks feel different when the sheet is in front of you. Try them inside a full run with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), which shows real spreadsheet grids, then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [15-minute diagnostic](../diagnostic.md) | Next: [Workbook and sheet commands](workbook-and-sheet-commands.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
