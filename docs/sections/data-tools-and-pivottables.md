<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [Lookups and logic](lookups-and-logic.md) · Next: [Charts and insert tools](charts-and-insert-tools.md)<!-- /nav:top -->

# Data tools and PivotTables

**In one line:** you organise and summarise lists: sorting, filtering, removing duplicates, splitting text, validating entries, conditional formatting and PivotTables.

These are the tools that turn a raw list into something a manager can read. SHL's Power User description talks about the "more advanced features of the program", and its separate multi-choice MS Excel test covers the ability to "maintain, organize, analyze and present numeric data". Normal User tasks can include a simple sort or filter; PivotTables, validation and What-If tools belong mostly to Power User.

## What it measures

- whether you can reorder and narrow a list without scrambling the rows
- whether you can clean data (duplicates, text in one column that should be in two)
- whether you can stop bad data getting in (Data Validation) and make important values stand out (Conditional Formatting)
- whether you can build a PivotTable and put each field in the right area

## How the questions look

A list of records with headers in row 1, and an instruction such as "Sort the list by Region A to Z, then by Sales largest to smallest" or "Create a PivotTable on a new sheet that shows total Sales for each Region." Dialog boxes matter here: the test often expects you to set options inside the Sort, Data Validation or Conditional Formatting dialogs.

Items 7 to 9 use this list in J1:K7.

| | J | K |
|---|---|---|
| **1** | Region | Sales |
| **2** | North | 120 |
| **3** | South | 80 |
| **4** | North | 45 |
| **5** | East | 60 |
| **6** | South | 30 |
| **7** | North | 15 |

## A method that works

1. **Click one cell inside the list first.** Sort, Filter, Remove Duplicates and PivotTable all detect the whole list from a single cell, as long as it has headers and no blank rows.
2. **Go to the Data tab for list tools.** Sort & Filter and Data Tools (Text to Columns, Remove Duplicates, Data Validation) are there. Conditional Formatting is the exception: it is on Home > Styles.
3. **Use the full Sort dialog for more than one key.** Data > Sort & Filter > Sort, then Add Level for each extra column.
4. **For a PivotTable, say the sentence "total X for each Y".** X goes in Values, Y goes in Rows. A second split ("by quarter") goes in Columns.
5. **Check that "My data has headers" is ticked** in Sort and Remove Duplicates, or the header row gets treated as data.

## Traps that cost points

- **Sorting one column on its own breaks the rows.** If Excel asks "Expand the selection?", the answer is almost always yes.
- **Filter hides rows; it does not delete them.** The hidden rows are still there and still in plain SUM totals.
- **Remove Duplicates compares only the columns you tick.** Ticking one column removes rows that share just that value.
- **Text to Columns overwrites the columns to the right.** Make sure they are empty first.
- **Conditional Formatting is not on the Data tab.** It lives on Home > Styles.
- **PivotTables do not update by themselves.** After changing the source data, use Refresh.
- **Values area defaults to Sum for numbers and Count for text.** If you see "Count of Sales", the column contains text or blanks.

## Timing

Single-dialog tasks (sort, filter, validation) take about a minute. A PivotTable task can take two to three minutes. Do not over-format the PivotTable; build what the task asks for and move on.

## Practice items

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. The PivotTable totals were checked by calculating them in a spreadsheet engine (see [Sources](../sources.md#what-is-our-own-guidance)).

**Item 1.** The task: "Sort the list by Region A to Z, and within each region by Sales from largest to smallest." What is the most direct route?

- A. Data > Sort & Filter > Filter, then sort each column from its drop-down
- B. Click in Region, then Data > Sort & Filter > Sort A to Z; then click in Sales and click Sort Largest to Smallest
- C. Home > Editing > Sort & Filter > Custom Sort, and choose Sort left to right
- D. Data > Sort & Filter > Sort; Sort by Region, A to Z; Add Level; Then by Sales, Largest to Smallest

**Item 2.** The task: "Show only the rows where Region is North." Which route?

- A. Data > Sort & Filter > Filter, then in the Region drop-down tick only North
- B. Home > Editing > Find & Select > Find "North"
- C. Data > Data Tools > Remove Duplicates on Region
- D. Data > Sort & Filter > Sort by Region

**Item 3.** A customer list has some rows entered twice, with every column identical. The task: "Delete the repeated rows, keeping one of each." Which command?

- A. Data > Data Tools > Remove Duplicates, with all columns ticked
- B. Home > Styles > Conditional Formatting > Highlight Cells Rules > Duplicate Values
- C. Data > Data Tools > Consolidate
- D. Data > Sort & Filter > Advanced, with no options

**Item 4.** Column A holds names like "Khan, Sara". The task: "Split the surnames into column A and the first names into column B." Which tool?

- A. Home > Alignment > Wrap Text
- B. Data > Data Tools > Text to Columns, Delimited, with Comma as the delimiter
- C. Formulas > Text > CONCAT
- D. Data > Data Tools > Text to Columns, Fixed width

**Item 5.** The task: "Allow only whole numbers from 1 to 10 in C2:C50." After selecting C2:C50, which setting?

- A. Data > Data Tools > Data Validation; Allow: List; Source 1,10
- B. Review > Protect > Allow Edit Ranges
- C. Home > Number > Number Format > Number, with 0 decimal places
- D. Data > Data Tools > Data Validation; Allow: Whole number; Data: between; Minimum 1; Maximum 10

**Item 6.** The task: "Give every value above 100 in K2:K7 a light red fill." After selecting K2:K7, which route?

- A. Home > Font > Fill Color > Red
- B. Home > Styles > Conditional Formatting > Highlight Cells Rules > Greater Than, enter 100, choose a light red fill
- C. Data > Sort & Filter > Filter > Number Filters > Greater Than
- D. Home > Styles > Format as Table

**Item 7.** The task: "Create a PivotTable that shows total Sales for each Region." In the PivotTable Fields pane, where do the two fields go?

- A. Region in Values, Sales in Rows
- B. Region in Rows, Sales in Values
- C. Both in Rows
- D. Region in Filters, Sales in Columns

**Item 8.** You build the PivotTable from item 7 on the list in J1:K7, with Sum of Sales. What total does it show for North?

- A. 180
- B. 120
- C. 3
- D. 350

**Item 9.** You change K3 from 80 to 90 after building the PivotTable. The PivotTable still shows South as 110. What do you do?

- A. Press Ctrl+Z
- B. Formulas > Calculation > Calculate Now
- C. Click inside the PivotTable, then PivotTable Analyze > Data > Refresh
- D. Rebuild the PivotTable from scratch

**Item 10.** B5 holds a formula that calculates monthly profit from a sales figure in B2. The task: "Find the sales figure in B2 that makes the profit in B5 exactly 5000." Which tool?

- A. Data > Forecast > What-If Analysis > Goal Seek; Set cell B2; To value 5000; By changing cell B5
- B. Data > Forecast > Forecast Sheet
- C. Data > Forecast > What-If Analysis > Goal Seek; Set cell B5; To value 5000; By changing cell B2
- D. Data > Data Tools > Data Validation on B5

<details>
<summary>Answers and explanations, items 1 to 10</summary>

**Item 1: D.** The Sort dialog with two levels sorts by Region first and by Sales inside each region, in one action. *Why not B:* sorting twice with the quick buttons leaves the list sorted by Sales, with the regions mixed together again, because the second sort reorders every row. (Doing the quick sorts in reverse order, Sales first and Region last, would work, but the dialog is the reliable way.) *Why not C:* left to right sorts columns, not rows.

**Item 2: A.** Filter adds drop-down arrows to the headers, and ticking only North hides the other rows. *Why not D:* sorting groups the North rows together but still shows everything. *Why not C:* Remove Duplicates would delete rows, not hide them.

**Item 3: A.** Remove Duplicates with every column ticked deletes rows that match another row in every column, keeping the first. *Why not B:* that highlights duplicates but deletes nothing. *Why not C:* Consolidate summarises data from several ranges.

**Item 4: B.** The comma separates the two parts, so Delimited with Comma splits "Khan, Sara" into "Khan" and " Sara". (Tick Space as well, or trim afterwards, to remove the leading space.) *Why not D:* names have different lengths, so a fixed split point would cut them in the wrong place. *Why not C:* CONCAT joins text; it does not split it.

**Item 5: D.** Data Validation with Allow: Whole number between 1 and 10 rejects decimals, text and numbers outside the range. *Why not C:* a number format only changes the display; you could still type 3.7 or 50. *Why not A:* a list of "1,10" would allow only the two values 1 and 10.

**Item 6: B.** Highlight Cells Rules > Greater Than applies the fill only to cells above the value, and it updates if the numbers change. *Why not A:* a manual fill colours every selected cell, whatever its value. *Why not C:* filtering hides rows; it does not colour them.

**Item 7: B.** "Total Sales for each Region" means one row per region (Rows) with Sales added up (Values). *Why not A:* putting the text field in Values would count the regions, not total the sales.

**Item 8: A.** The North rows are 120, 45 and 15, which add up to 180. *Why not C:* 3 is the number of North rows, which a Count would show. *Why not D:* 350 is the grand total for all regions.

**Item 9: C.** A PivotTable stores a snapshot of its source, so you Refresh it after the source changes. South would then show 120. *Why not B:* Calculate Now recalculates formulas; PivotTables are not formulas.

**Item 10: C.** Goal Seek changes one input cell until a formula cell reaches the value you want. The formula (B5) is the Set cell and the input (B2) is the changing cell. *Why not A:* the Set cell must contain a formula, and B2 is the input.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer | D | A | A | B | D | B | B | A | C | C |

- **9 to 10:** you handle lists like an analyst. Make sure you can also do each one quickly in a real sheet.
- **6 to 8:** the usual misses are multi-level sorting and where Conditional Formatting lives. Reread the traps list.
- **5 or fewer:** build the list above in Excel and do every item for real, including a PivotTable. Fifteen minutes of hands-on work fixes most of this section.

## Next step

PivotTables and dialogs need practice with a real-looking grid. The [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) gives you a timed run; come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [Lookups and logic](lookups-and-logic.md) | Next: [Charts and insert tools](charts-and-insert-tools.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
