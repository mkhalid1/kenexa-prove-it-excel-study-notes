<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [Formulas and functions](formulas-and-functions.md) · Next: [Data tools and PivotTables](data-tools-and-pivottables.md)<!-- /nav:top -->

# Lookups and logic

**In one line:** you pull values out of a table (VLOOKUP, INDEX and MATCH, XLOOKUP), add or count with conditions (SUMIF, COUNTIFS) and make decisions with IF, AND, OR and IFERROR.

This is Power User territory. SHL describes the Power User test as separating candidates with "limited exposure" from those "conversant with the full functionality of the software", with "advanced formatting and formula writing" as the main topics. Lookups and conditional formulas are the formula writing most office roles need, so they get their own page. If your invitation says Normal User, skim this page; if it says Power User or Whole Test, study it.

## What it measures

- whether you can find a value in a table by a key, and control what happens when the key is missing
- whether you know the difference between an exact and an approximate match
- whether you can add or count only the rows that meet one or more conditions
- whether you can nest IF with AND or OR to express a business rule

## How the questions look

A small table on the sheet and an instruction such as "In H2, use VLOOKUP to return the stock level for the code in G2" or "In B12, total the sales for the North region only." The instruction often names the function. If it does, use that function, even if you know a newer one.

All items on this page use this table in D1:F6, plus a mark of 75 in G2.

| | D | E | F | G |
|---|---|---|---|---|
| **1** | Code | Item | Stock | Mark |
| **2** | P10 | Pens | 40 | 75 |
| **3** | P20 | Paper | 15 | |
| **4** | P30 | Folders | 0 | |
| **5** | P40 | Stapler | 8 | |
| **6** | P50 | Tape | 22 | |

## A method that works

1. **Name the four parts of the lookup before typing.** What am I looking for, where do I look, which column holds the answer, exact or approximate?
2. **For VLOOKUP, count columns from the left edge of the table, starting at 1.** In D1:F6, D is 1, E is 2, F is 3.
3. **Type FALSE (or 0) as the last VLOOKUP argument unless told otherwise.** Exact match is what almost every business task needs.
4. **For conditional sums, write the condition in quotes with its operator.** `">10"`, `"<>0"`, `"North"`.
5. **Build nested IFs from the top band down.** Test the highest threshold first, then the next, then give the fallback.
6. **Wrap with IFERROR last,** once the inner formula works, so a real mistake does not hide behind a friendly message.

## Traps that cost points

- **Leaving out the last VLOOKUP argument means approximate match.** On an unsorted list, or when the key is missing, it can return a wrong value with no error.
- **VLOOKUP only looks to the right.** It cannot return a column to the left of the key column. INDEX with MATCH, or XLOOKUP, can.
- **MATCH needs 0 as its third argument for an exact match.** Without it, MATCH also does an approximate match.
- **#N/A means "not found".** It is not a syntax error. IFERROR or IFNA can replace it with a message.
- **SUMIF has the condition range first and the sum range last.** `=SUMIF(J2:J7,"North",K2:K7)` totals K where J is North.
- **COUNTIFS needs every condition to be true.** Two conditions on the same column create a range, such as "more than 0 and less than 20".
- **AND needs all conditions; OR needs any one.** Mixing them up flips the result.

## Timing

Lookup and nested IF tasks take the longest on the test: allow up to two to three minutes each, and make up the time on formatting tasks. If the instruction names a function you rarely use, write the arguments as words first in your head, then type.

## Practice items

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. Every result was checked by calculating the sheet in a spreadsheet engine (see [Sources](../sources.md#what-is-our-own-guidance)).

**Item 1.** What does `=VLOOKUP("P30",D2:F6,3,FALSE)` return?

- A. Folders
- B. #N/A
- C. P30
- D. 0

**Item 2.** What does `=VLOOKUP("P35",D2:F6,2,FALSE)` return?

- A. Stapler
- B. 0
- C. Folders
- D. #N/A

**Item 3.** What does `=IFERROR(VLOOKUP("P35",D2:F6,2,FALSE),"Not found")` return?

- A. Folders
- B. FALSE
- C. Not found
- D. #N/A

**Item 4.** What does `=INDEX(E2:E6,MATCH(22,F2:F6,0))` return?

- A. Tape
- B. P50
- C. 22
- D. 5

**Item 5.** In Excel for Microsoft 365, what does `=XLOOKUP("Paper",E2:E6,D2:D6)` return?

- A. #N/A, because XLOOKUP cannot look to the left
- B. P20
- C. 15
- D. 2

**Item 6.** What does `=SUMIF(F2:F6,">10")` return?

- A. 3
- B. 85
- C. 77
- D. 62

**Item 7.** What does `=COUNTIFS(F2:F6,">0",F2:F6,"<20")` return?

- A. 4
- B. 2
- C. 3
- D. 1

**Item 8.** What does `=IF(AND(F4=0,D4="P30"),"Reorder","OK")` return?

- A. Reorder
- B. OK
- C. TRUE
- D. #VALUE!

**Item 9.** What does `=IF(OR(F5>10,F6>10),"Yes","No")` return?

- A. Yes
- B. FALSE
- C. 22
- D. No

**Item 10.** What does `=VLOOKUP("P35",D2:F6,2,TRUE)` return? (The codes in column D are sorted A to Z.)

- A. #N/A
- B. Folders
- C. Stapler
- D. Paper

**Item 11.** What does `=IF(G2>=90,"A",IF(G2>=75,"B","C"))` return?

- A. A
- B. #NAME?
- C. B
- D. C

<details>
<summary>Answers and explanations, items 1 to 11</summary>

**Item 1: D.** VLOOKUP finds P30 in the first column (row 4 of the sheet) and returns the third column of the table, Stock, which is 0. *Why not A:* Folders is column 2. *Why not B:* P30 exists, so there is a match.

**Item 2: D.** There is no P35 and the match type is FALSE (exact), so VLOOKUP returns #N/A. *Why not C:* only an approximate match would settle for the nearest smaller code.

**Item 3: C.** The inner VLOOKUP returns #N/A, as in item 2, and IFERROR replaces any error with the text you give it. *Why not D:* IFERROR catches #N/A.

**Item 4: A.** MATCH looks for 22 in F2:F6 with an exact match and finds it in position 5. INDEX then returns the fifth value of E2:E6, which is Tape. *Why not D:* 5 is what MATCH returns on its own; INDEX turns the position into the value.

**Item 5: B.** XLOOKUP looks for "Paper" in E2:E6 and returns the matching value from D2:D6, which is P20. XLOOKUP can return a column to the left of the search column, which VLOOKUP cannot. *Why not A:* that limit belongs to VLOOKUP. *Why not D:* 2 is the position, which XLOOKUP does not return.

**Item 6: C.** With only one range given, SUMIF tests and adds the same cells. The values above 10 are 40, 15 and 22, which total 77. *Why not B:* 85 is the sum of every value, including 0 and 8. *Why not A:* 3 is how many values are above 10, which is what COUNTIF would return.

**Item 7: B.** Both conditions must be true: more than 0 and less than 20. Only 15 and 8 qualify, so the count is 2. *Why not C:* 0 fails "more than 0" and is not counted.

**Item 8: A.** F4 is 0 and D4 is P30, so both tests are true, AND returns TRUE, and IF returns "Reorder". *Why not B:* "OK" needs at least one test to be false.

**Item 9: A.** F5 is 8, which is not above 10, but F6 is 22, which is. OR needs only one true test, so IF returns "Yes". *Why not D:* that would be the result with AND.

**Item 10: B.** With TRUE (approximate match) on a sorted list, VLOOKUP returns the row with the largest code that is not greater than P35. That is P30, so it returns Folders from column 2. No error appears, which is why approximate match is dangerous on codes. *Why not A:* only an exact match gives #N/A here.

**Item 11: C.** G2 is 75. The first test, 75 >= 90, is false, so Excel moves to the inner IF. 75 >= 75 is true, so the result is "B". *Why not D:* "C" is only returned when both tests fail.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Answer | D | D | C | A | B | C | B | A | A | B | C |

- **10 to 11:** you are ready for the formula side of the Power User test.
- **7 to 9:** check whether your misses cluster on match type (items 2, 10) or on conditional maths (items 6, 7). Practise that cluster in a real sheet.
- **6 or fewer:** go back to the method and write the four parts of each lookup in words before you type it. Then rebuild the table above in Excel and try each formula yourself.

## Next step

Lookups take longest under time pressure, so time yourself. The [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) is a full timed run; come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [Formulas and functions](formulas-and-functions.md) | Next: [Data tools and PivotTables](data-tools-and-pivottables.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
