<!-- nav:top -->
[Contents](../../README.md#contents) · Previous: [Workbook and sheet commands](workbook-and-sheet-commands.md) · Next: [Lookups and logic](lookups-and-logic.md)
<!-- /nav:top -->

# Formulas and functions

**In one line:** you write or read formulas: arithmetic, the everyday functions (SUM, AVERAGE, COUNT, MIN, MAX, ROUND, IF) and cell references that copy correctly.

SHL names "using formulas" as part of the Normal User test and "formula writing" as a main topic of the Power User test. On the Normal User test the formulas are short. On the Power User test they get longer and are combined with lookups and conditions, which have their own page: [Lookups and logic](lookups-and-logic.md).

## What it measures

- whether you can enter a formula that returns the right result for the right range
- whether you know what each common function does with blanks, text and zeros
- whether you understand relative, absolute and mixed references, so a formula still works after you copy it
- whether you can read an error value and know what caused it

## How the questions look

An instruction such as "In B10, enter a formula that adds B2:B9" or "Copy the formula in C2 down to C8." You type into the cell or the formula bar, or use AutoSum or the Insert Function dialog. The test usually checks the result and the formula, so a typed number that happens to match the total is not the same as a formula.

All items on this page use this sheet. A5 is empty and A6 holds the text "none".

| | A |
|---|---|
| **1** | Units |
| **2** | 12 |
| **3** | 7 |
| **4** | 0 |
| **5** | |
| **6** | none |
| **7** | 21 |

## A method that works

1. **Start every formula with =.** Without it, Excel stores your typing as text.
2. **Say the range before you type it.** "B2 to B9" becomes `B2:B9`. Check the first and last cell against the instruction.
3. **Click cells instead of typing addresses when you can.** Clicking avoids typos like `B29` for `B2:B9`.
4. **Ask what the formula will do when copied.** If a reference must stay fixed (a rate, a total, a header), press F4 after typing it to make it absolute, for example `$F$1`.
5. **Press Enter, then read the result.** If it looks wrong, select the cell and read the formula bar before moving on.

## Traps that cost points

- **COUNT counts numbers only.** COUNTA counts anything that is not empty, text included. Neither counts empty cells.
- **AVERAGE skips blanks and text but not zeros.** A 0 lowers the average. An empty cell does not.
- **Relative references move when copied.** `=B2*F1` copied down one row becomes `=B3*F2`. If F1 is a fixed rate, it must be `$F$1`.
- **Mixed references fix one part only.** `$A2` keeps column A but lets the row change. `A$2` keeps row 2 but lets the column change.
- **Order of operations is not left to right.** Powers come first, then multiplication and division, then addition and subtraction. Use brackets when in doubt.
- **ROUND, ROUNDUP and ROUNDDOWN change the value.** Decrease Decimal only changes the display.
- **#DIV/0! means a divisor of zero or an empty cell.** #NAME? means a misspelt function name. #REF! means a reference to a cell that no longer exists.

## Timing

Short formulas should take 45 to 90 seconds. Longer Power User formulas can take two minutes or more. If a formula is fighting you, type the simplest version that answers the task and move on; a correct plain formula beats a clever one you never finish.

## Practice items

These 2 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. Every result was checked by calculating the sheet in a spreadsheet engine (see [Sources](../sources.md#what-is-our-own-guidance)).

**Item 1.** What does `=COUNTA(A2:A7)` return?

- A. 5
- B. 4
- C. 6
- D. 3

**Item 2.** B2 holds `=$A2*B$1`. You copy B2 to C3 (one column right, one row down). What formula is in C3?

- A. `=$A2*C$1`
- B. `=$A3*C$1`
- C. `=$B3*C$1`
- D. `=$A3*C$2`

<details>
<summary>Answers and explanations, items 1 and 2</summary>

**Item 1: A.** COUNTA counts every non-empty cell: 12, 7, 0, "none" and 21. That is 5. Only A5 is skipped. *Why not B:* 4 is what COUNT returns, because COUNT ignores the text.

**Item 2: B.** In `$A2`, the column is fixed and the row is free, so moving down one row gives `$A3`. In `B$1`, the row is fixed and the column is free, so moving right one column gives `C$1`. *Why not D:* the dollar sign before 1 keeps row 1.

</details>

Want more? The [free timed Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) has a full 30-question run with real spreadsheet grids, every answer explained.

## Score yourself

| Item | 1 | 2 |
|---|---|---|
| Answer | A | B |

- **2 of 2:** your formula basics are solid. Move on to [Lookups and logic](lookups-and-logic.md) if you face the Power User test.
- **1 of 2:** look at whether your misses were about blanks and text (item 1) or about references (item 2). Fix that group first.
- **0 of 2:** rebuild the sheet above in Excel, type each formula, and predict the result before pressing Enter. Do it twice.

## Next step

Typing formulas into a simulated sheet against the clock is a skill of its own. Practise it with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->
← Previous: [Workbook and sheet commands](workbook-and-sheet-commands.md) | Next: [Lookups and logic](lookups-and-logic.md) → | [Back to contents](../../README.md#contents)
<!-- /nav:bottom -->
