<!-- nav:top -->
[Contents](../../README.md#contents) · Previous: [15-minute diagnostic](../diagnostic.md) · Next: [Workbook and sheet commands](workbook-and-sheet-commands.md)
<!-- /nav:top -->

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

These 2 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. Ribbon paths are for Excel for Microsoft 365 and Excel 2016 or later on Windows.

**Item 1.** Cell B2 holds 0.256. The task: "Make B2 display 25.6%." Which action does this?

- A. Type 25.6 into B2, then apply Percent Style
- B. Home > Number > Percent Style, then Home > Number > Increase Decimal once
- C. Home > Number > Comma Style, then Increase Decimal once
- D. Home > Number > Percent Style only

**Item 2.** After you apply a long date format, cell C3 shows `########`. What is the problem, and what fixes it?

- A. The column is too narrow; widen column C, for example with Home > Cells > Format > AutoFit Column Width
- B. The cell has a formula error; use Formulas > Formula Auditing > Error Checking
- C. The date is invalid; retype it
- D. The text is too long; apply Wrap Text

<details>
<summary>Answers and explanations, items 1 and 2</summary>

**Item 1: B.** Percent Style multiplies the display by 100 and shows no decimals, so 0.256 first appears as 26%. One click of Increase Decimal shows one decimal place: 25.6%. *Why not D:* Percent Style alone rounds the display to 26%. *Why not A:* typing 25.6 and then applying Percent Style shows 2560%, because Excel treats the stored 25.6 as 2560 percent.

**Item 2: A.** A row of hash marks on a number or date means the value is fine but the column cannot show it at that width. AutoFit Column Width (or double-clicking the column border) widens it to fit. *Why not D:* Wrap Text does not help with numbers and dates; they are never broken across lines.

</details>

Want more? The [free timed Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) has a full 30-question run with real spreadsheet grids, every answer explained.

## Score yourself

| Item | 1 | 2 |
|---|---|---|
| Answer | B | A |

- **2 of 2:** formatting is a strength. Keep it fast and move your study time to formulas.
- **1 of 2:** reread the traps list. The usual misses are Delete versus Clear Formats and display versus stored value.
- **0 of 2:** open Excel and do each item for real, then say out loud which Home group each command lives in. Ten minutes of this fixes most of it.

## Next step

Formatting tasks feel different when the sheet is in front of you. Try them inside a full run with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), which shows real spreadsheet grids, then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->
← Previous: [15-minute diagnostic](../diagnostic.md) | Next: [Workbook and sheet commands](workbook-and-sheet-commands.md) → | [Back to contents](../../README.md#contents)
<!-- /nav:bottom -->
