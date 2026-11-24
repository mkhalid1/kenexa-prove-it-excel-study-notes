<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [Workbook and sheet commands](workbook-and-sheet-commands.md) · Next: [Lookups and logic](lookups-and-logic.md)<!-- /nav:top -->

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

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. Every result was checked by calculating the sheet in a spreadsheet engine (see [Sources](../sources.md#what-is-our-own-guidance)).

**Item 1.** What does `=SUM(A2:A7)` return?

- A. 40
- B. #VALUE!
- C. 39
- D. 19

**Item 2.** What does `=AVERAGE(A2:A7)` return?

- A. 8
- B. 13.33
- C. 6.67
- D. 10

**Item 3.** What does `=COUNTA(A2:A7)` return?

- A. 5
- B. 4
- C. 6
- D. 3

**Item 4.** C2 holds `=B2*$F$1`. You copy C2 down to C3. What formula is in C3?

- A. `=B2*$F$1`
- B. `=B3*$F$2`
- C. `=B3*$F$1`
- D. `=C3*$G$1`

**Item 5.** B2 holds `=$A2*B$1`. You copy B2 to C3 (one column right, one row down). What formula is in C3?

- A. `=$A2*C$1`
- B. `=$A3*C$1`
- C. `=$B3*C$1`
- D. `=$A3*C$2`

**Item 6.** What does `=2+3*4^2` return?

- A. 146
- B. 400
- C. 98
- D. 50

**Item 7.** Cell D2 holds 7.456. The task: "In E2, return D2 cut down to one decimal place, never rounding up." Which formula gives 7.4?

- A. `=INT(D2)`
- B. `=ROUNDDOWN(D2,1)`
- C. `=ROUNDUP(D2,1)`
- D. `=ROUND(D2,1)`

**Item 8.** What does `=IF(A2>=12,"Pass","Review")` return?

- A. 12
- B. Review
- C. Pass
- D. TRUE

**Item 9.** What does `=A2/A5` return?

- A. 0
- B. #DIV/0!
- C. #VALUE!
- D. 12

**Item 10.** What does `=COUNTIF(A2:A7,">5")` return?

- A. 3
- B. 4
- C. 40
- D. 2

<details>
<summary>Answers and explanations, items 1 to 10</summary>

**Item 1: A.** SUM adds the numbers 12, 7, 0 and 21 and ignores the empty cell and the text "none": 40. *Why not B:* SUM over a range skips text quietly. You only get #VALUE! when text is used directly in arithmetic, such as `=A2+A6`.

**Item 2: D.** AVERAGE uses the four numbers (12, 7, 0, 21), so 40 / 4 = 10. The zero counts; the blank and the text do not. *Why not C:* 6.67 would divide by 6, treating every cell as a number. *Why not B:* 13.33 leaves out the zero, which is wrong because 0 is a number.

**Item 3: A.** COUNTA counts every non-empty cell: 12, 7, 0, "none" and 21. That is 5. Only A5 is skipped. *Why not B:* 4 is what COUNT returns, because COUNT ignores the text.

**Item 4: C.** The relative part B2 moves down with the copy to B3. The absolute part `$F$1` never moves. *Why not B:* the dollar signs stop the row changing, so F1 stays F1.

**Item 5: B.** In `$A2`, the column is fixed and the row is free, so moving down one row gives `$A3`. In `B$1`, the row is fixed and the column is free, so moving right one column gives `C$1`. *Why not D:* the dollar sign before 1 keeps row 1.

**Item 6: D.** The power comes first: 4^2 = 16. Then multiplication: 3 × 16 = 48. Then addition: 2 + 48 = 50. *Why not B:* 400 is ((2+3)×4)^2, which ignores the order of operations entirely.

**Item 7: B.** ROUNDDOWN always rounds toward zero, so 7.456 becomes 7.4. *Why not D:* ROUND looks at the next digit (5) and rounds up to 7.5. *Why not A:* INT gives the whole number 7.

**Item 8: C.** A2 is 12, and 12 >= 12 is true, so IF returns the first text, "Pass". *Why not B:* `>=` includes equal values. Only `>` would return "Review" here.

**Item 9: B.** A5 is empty, and Excel treats an empty cell as zero in arithmetic, so the formula divides by zero. *Why not A:* dividing into zero would give 0; dividing by zero is an error.

**Item 10: A.** The numbers greater than 5 are 12, 7 and 21, so the count is 3. COUNTIF ignores the blank, the 0 and the text. *Why not C:* 40 is the sum; COUNTIF counts matching cells, it does not add them.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer | A | D | A | C | B | D | B | C | B | A |

- **9 to 10:** your formula basics are solid. Move on to [Lookups and logic](lookups-and-logic.md) if you face the Power User test.
- **6 to 8:** look at whether your misses were about blanks and text (items 1 to 3, 10) or about references (items 4 and 5). Fix that group first.
- **5 or fewer:** rebuild the sheet above in Excel, type each formula, and predict the result before pressing Enter. Do it twice.

## Next step

Typing formulas into a simulated sheet against the clock is a skill of its own. Practise it with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [Workbook and sheet commands](workbook-and-sheet-commands.md) | Next: [Lookups and logic](lookups-and-logic.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
