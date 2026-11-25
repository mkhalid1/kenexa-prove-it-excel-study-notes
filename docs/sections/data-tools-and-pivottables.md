<!-- nav:top -->
[Contents](../../README.md#contents) · Previous: [Lookups and logic](lookups-and-logic.md) · Next: [Charts and insert tools](charts-and-insert-tools.md)
<!-- /nav:top -->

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

Item 2 uses this list in J1:K7.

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

These 2 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. The PivotTable totals were checked by calculating them in a spreadsheet engine (see [Sources](../sources.md#what-is-our-own-guidance)).

**Item 1.** The task: "Sort the list by Region A to Z, and within each region by Sales from largest to smallest." What is the most direct route?

- A. Data > Sort & Filter > Filter, then sort each column from its drop-down
- B. Click in Region, then Data > Sort & Filter > Sort A to Z; then click in Sales and click Sort Largest to Smallest
- C. Home > Editing > Sort & Filter > Custom Sort, and choose Sort left to right
- D. Data > Sort & Filter > Sort; Sort by Region, A to Z; Add Level; Then by Sales, Largest to Smallest

**Item 2.** The task: "Create a PivotTable that shows total Sales for each Region." In the PivotTable Fields pane, where do the two fields go?

- A. Region in Values, Sales in Rows
- B. Region in Rows, Sales in Values
- C. Both in Rows
- D. Region in Filters, Sales in Columns

<details>
<summary>Answers and explanations, items 1 and 2</summary>

**Item 1: D.** The Sort dialog with two levels sorts by Region first and by Sales inside each region, in one action. *Why not B:* sorting twice with the quick buttons leaves the list sorted by Sales, with the regions mixed together again, because the second sort reorders every row. (Doing the quick sorts in reverse order, Sales first and Region last, would work, but the dialog is the reliable way.) *Why not C:* left to right sorts columns, not rows.

**Item 2: B.** "Total Sales for each Region" means one row per region (Rows) with Sales added up (Values). *Why not A:* putting the text field in Values would count the regions, not total the sales.

</details>

Want more? The [free timed Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) has a full 30-question run with real spreadsheet grids, every answer explained.

## Score yourself

| Item | 1 | 2 |
|---|---|---|
| Answer | D | B |

- **2 of 2:** you handle lists like an analyst. Make sure you can also do each one quickly in a real sheet.
- **1 of 2:** the usual misses are multi-level sorting and where Conditional Formatting lives. Reread the traps list.
- **0 of 2:** build the list above in Excel and do every item for real, including a PivotTable. Fifteen minutes of hands-on work fixes most of this section.

## Next step

PivotTables and dialogs need practice with a real-looking grid. The [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel) gives you a timed run; come back to the traps list for anything you missed.

---

<!-- nav:bottom -->
← Previous: [Lookups and logic](lookups-and-logic.md) | Next: [Charts and insert tools](charts-and-insert-tools.md) → | [Back to contents](../../README.md#contents)
<!-- /nav:bottom -->
