<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [Formatting and editing](formatting-and-editing.md) · Next: [Formulas and functions](formulas-and-functions.md)<!-- /nav:top -->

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

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test.

**Item 1.** The task: "Keep the column headings in row 1 on screen while you scroll down. Nothing else should freeze." Which command?

- A. Page Layout > Page Setup > Print Titles
- B. View > Window > Freeze Panes > Freeze Top Row
- C. View > Window > Split
- D. View > Window > Freeze Panes > Freeze First Column

**Item 2.** The task: "Freeze rows 1 and 2 and column A, so they stay visible when you scroll in any direction." Which cell do you select before choosing View > Window > Freeze Panes > Freeze Panes?

- A. B2
- B. B3
- C. A3
- D. C3

**Item 3.** The task: "Insert one new blank row between the current rows 4 and 5." Which selection, followed by Home > Cells > Insert > Insert Sheet Rows, does this?

- A. Select row 4
- B. Select cell A6
- C. Select row 5
- D. Select rows 4 and 5

**Item 4.** Column D holds working figures that other cells use in formulas. The task: "Stop column D showing, without losing its data." Which action?

- A. Select column D and press Delete
- B. Right-click the column D heading and choose Delete
- C. Select column D and choose Home > Editing > Clear > Clear All
- D. Right-click the column D heading and choose Hide

**Item 5.** You type Monday in A1, then drag the fill handle (the small square at the bottom-right of the cell) down to A7. What does A7 show?

- A. Saturday
- B. Monday7
- C. Sunday
- D. Monday

**Item 6.** A1 holds 5 and A2 holds 10. You select A1:A2 and drag the fill handle down to A6. What does A6 show?

- A. 30
- B. 25
- C. 50
- D. 10

**Item 7.** The task: "Make an exact copy of the sheet Jan in the same workbook, leaving the original in place." Which route does this?

- A. Home > Cells > Insert > Insert Sheet
- B. Right-click the Jan tab > Move or Copy, tick Create a copy, then OK
- C. Right-click the Jan tab > Rename
- D. Right-click the Jan tab > Move or Copy, choose a position, leave Create a copy unticked, then OK

**Item 8.** A workbook has three sheets: Data, Summary and Notes. Summary is the active sheet when you use File > Save As and choose CSV (Comma delimited). What does the CSV file contain?

- A. The values and formulas on all three sheets
- B. The values on Data only, because it is the first sheet
- C. All three sheets, one after another
- D. The values on Summary only

**Item 9.** The task: "Stop other users changing any cell on the sheet Rates." Which command?

- A. Review > Protect > Protect Sheet
- B. File > Info > Mark as Final
- C. Home > Cells > Format > Lock Cell, and nothing else
- D. Review > Protect > Protect Workbook

**Item 10.** The task: "Show the formulas in the cells instead of their results, so you can check them." Which command?

- A. Formulas > Formula Auditing > Show Formulas
- B. View > Show > Formula Bar
- C. Formulas > Calculation > Calculation Options > Manual
- D. Formulas > Formula Auditing > Trace Precedents

<details>
<summary>Answers and explanations, items 1 to 10</summary>

**Item 1: B.** Freeze Top Row locks row 1 only, whatever cell is selected. *Why not D:* that locks column A, not row 1. *Why not A:* Print Titles repeats rows on printed pages; it does nothing on screen.

**Item 2: B.** Freeze Panes keeps every row above and every column to the left of the selected cell. B3 has rows 1 and 2 above it and column A to its left. *Why not C:* A3 freezes rows 1 and 2 but no columns. *Why not A:* B2 freezes only row 1 and column A.

**Item 3: C.** A new row is inserted above the selected row. Selecting row 5 puts the blank row between the old rows 4 and 5, and the old row 5 becomes row 6. *Why not A:* that would insert above row 4. *Why not D:* selecting two rows inserts two new rows.

**Item 4: D.** Hide keeps the column and its values, so formulas that use column D keep working. *Why not B:* Delete removes the column and breaks formulas that refer to it, which then show #REF!. *Why not A and C:* both empty the cells.

**Item 5: C.** Excel recognises day names as a series. A1 to A7 fill as Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday. *Why not D:* a single number would just copy, but day names follow the built-in list.

**Item 6: A.** With two cells selected, Excel continues the step between them: 5, 10, 15, 20, 25, 30. A6 is the sixth value, 30. *Why not D:* copying only happens when you drag one plain number on its own.

**Item 7: B.** Move or Copy with Create a copy ticked adds a duplicate, named Jan (2), and leaves the original alone. *Why not D:* without the tick, the sheet is moved, not copied. *Why not A:* Insert Sheet adds a blank sheet.

**Item 8: D.** CSV is a single-sheet, values-only format, so Excel saves the active sheet's values and warns that other sheets will not be kept. *Why not A:* CSV cannot store formulas; it stores the results as text.

**Item 9: A.** Protect Sheet locks the cells on the active sheet, because all cells are locked by default until you unlock them. *Why not D:* Protect Workbook protects the structure (adding, moving, renaming sheets), not cell contents. *Why not C:* the Lock Cell setting has no effect until the sheet is protected.

**Item 10: A.** Show Formulas (Ctrl+`) switches every cell to show its formula. Click it again to go back. *Why not D:* Trace Precedents draws arrows to the cells a formula uses; it does not show the formulas. *Why not B:* the formula bar shows one cell's formula at a time.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer | B | B | C | D | C | A | B | D | A | A |

- **9 to 10:** you know the workbook well. These are free marks on test day; just keep them fast.
- **6 to 8:** your misses are probably anchor cells (Insert, Freeze Panes). Practise both in a real sheet five times each.
- **5 or fewer:** spend 20 minutes right-clicking every part of a sheet (row numbers, column letters, sheet tabs) and reading the menus. Most of this section lives there.

## Next step

Practise these commands under a clock with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [Formatting and editing](formatting-and-editing.md) | Next: [Formulas and functions](formulas-and-functions.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
