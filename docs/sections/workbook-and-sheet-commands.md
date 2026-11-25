<!-- nav:top -->
[Contents](../../README.md#contents) · Previous: [Formatting and editing](formatting-and-editing.md) · Next: [Formulas and functions](formulas-and-functions.md)
<!-- /nav:top -->

# Workbook and sheet commands

**In one line:** you move around the workbook and manage its structure: rows, columns, sheets, views, saving and protection.

SHL's description of the Normal User test includes "navigation through the application" and the ability to "edit, develop, and create Excel Workbooks". In practice that means the everyday commands an office user runs dozens of times a week without thinking. The test checks that you can find them on purpose.

## What it measures

Whether you can change the shape of a workbook safely:

- inserting, deleting, hiding and resizing rows and columns in the right place
- adding, renaming, moving, copying and colouring sheets
- controlling what stays on screen (Freeze Panes, Split, Zoom, Show Formulas)
- saving in the right format and protecting what should not change

## How the questions look

A sheet with an instruction such as "Insert a new row above row 6", "Rename the sheet Sheet2 to Budget" or "Freeze the top row." You do it in the simulated window. Some tasks start with the right cell already selected. Others expect you to select it yourself, and the selection is part of the task.

## A method that works

1. **Find the anchor cell or row.** Insert goes above the selected row and to the left of the selected column. Freeze Panes freezes everything above and to the left of the selected cell. Decide the anchor before you click anything.
2. **Prefer the right-click menu for rows, columns and sheet tabs.** Right-clicking a row number, column letter or sheet tab shows Insert, Delete, Hide, Rename and Move or Copy in one place. The same commands also sit under Home > Cells.
3. **For views, go to the View tab.** Freeze Panes, Split, Zoom and Page Break Preview all live there.
4. **For protection, go to the Review tab.** Protect Sheet and Protect Workbook are in the Protect group.
5. **Check the result on screen.** After inserting a row, the new row should be blank and the old row 6 should now be row 7.

## Traps that cost points

- **Insert goes above, not below.** To add a row under row 5, select row 6.
- **Selecting a cell is not selecting a row.** Insert with one cell selected opens a dialog asking whether to shift cells or insert an entire row. Click the row number to insert a whole row in one step.
- **Freeze Panes depends on the active cell.** Select the first cell that should scroll, which is one row below and one column right of what stays fixed.
- **Hide is not Delete.** Hidden columns keep their data and still feed formulas.
- **Protect Sheet and Protect Workbook do different jobs.** Protect Sheet stops changes to cells. Protect Workbook (structure) stops sheets being added, deleted, moved or renamed.
- **CSV keeps one sheet only.** Saving as CSV writes the active sheet's values and drops other sheets, formatting and formulas.

## Timing

These tasks are short. Aim for 30 to 45 seconds each. The time sink is hunting for a command that is under right-click; if the ribbon search takes longer than 15 seconds, try right-clicking the object you want to change.

## Practice items

These 2 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test.

**Item 1.** The task: "Freeze rows 1 and 2 and column A, so they stay visible when you scroll in any direction." Which cell do you select before choosing View > Window > Freeze Panes > Freeze Panes?

- A. B2
- B. B3
- C. A3
- D. C3

**Item 2.** A workbook has three sheets: Data, Summary and Notes. Summary is the active sheet when you use File > Save As and choose CSV (Comma delimited). What does the CSV file contain?

- A. The values and formulas on all three sheets
- B. The values on Data only, because it is the first sheet
- C. All three sheets, one after another
- D. The values on Summary only

<details>
<summary>Answers and explanations, items 1 and 2</summary>

**Item 1: B.** Freeze Panes keeps every row above and every column to the left of the selected cell. B3 has rows 1 and 2 above it and column A to its left. *Why not C:* A3 freezes rows 1 and 2 but no columns. *Why not A:* B2 freezes only row 1 and column A.

**Item 2: D.** CSV is a single-sheet, values-only format, so Excel saves the active sheet's values and warns that other sheets will not be kept. *Why not A:* CSV cannot store formulas; it stores the results as text.

</details>

Want more? The [free timed Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) has a full 30-question run with real spreadsheet grids, every answer explained.

## Score yourself

| Item | 1 | 2 |
|---|---|---|
| Answer | B | D |

- **2 of 2:** you know the workbook well. These are free marks on test day; just keep them fast.
- **1 of 2:** your misses are probably anchor cells (Insert, Freeze Panes). Practise both in a real sheet five times each.
- **0 of 2:** spend 20 minutes right-clicking every part of a sheet (row numbers, column letters, sheet tabs) and reading the menus. Most of this section lives there.

## Next step

Practise these commands under a clock with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->
← Previous: [Formatting and editing](formatting-and-editing.md) | Next: [Formulas and functions](formulas-and-functions.md) → | [Back to contents](../../README.md#contents)
<!-- /nav:bottom -->
