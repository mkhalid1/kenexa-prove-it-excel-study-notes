<!-- nav:top -->[Contents](../../README.md#contents) · Previous: [Data tools and PivotTables](data-tools-and-pivottables.md) · Next: [Page layout and printing](page-layout-and-printing.md)<!-- /nav:top -->

# Charts and insert tools

**In one line:** you add things to the sheet from the Insert tab (charts, pictures, links, notes, symbols, sparklines) and adjust charts so they say what the task asks.

Charts and inserted objects are part of "changing the overall appearance of the spreadsheet", which SHL lists for the Normal User test. Chart editing (switching rows and columns, moving a chart, adding labels) is more typical of Power User tasks.

## What it measures

- whether you can pick the chart type that fits the data and the question
- whether you can find the chart tools that appear only when a chart is selected
- whether you know the Insert tab well enough to add a link, picture, symbol or sparkline without hunting
- whether you know a note from a comment in current Excel

## How the questions look

A selected range and an instruction such as "Insert a clustered column chart of A1:B6", "Add data labels to the chart" or "Insert a hyperlink in A10 to the address shown." Chart tasks usually start with a chart already on the sheet, so the first step is clicking it to show the chart tabs.

## A method that works

1. **Select the data, including headers, before inserting a chart.** Excel uses the headers for the legend and axis labels.
2. **Match the chart to the question.** Compare categories: column or bar. Show a trend over time: line. Show parts of one whole: pie. Show two measures against each other: scatter.
3. **Click the chart before looking for chart commands.** The Chart Design and Format tabs only appear while a chart is selected.
4. **Use Chart Design > Add Chart Element** for titles, data labels, legends, axes and gridlines. The plus button beside the chart does the same job.
5. **For everything else, read the Insert tab group names.** Tables, Illustrations, Charts, Sparklines, Links, Text, Symbols. The group name usually tells you where to click.

## Traps that cost points

- **The chart tabs are hidden until you click the chart.** If you cannot find Chart Design, the chart is not selected.
- **Pie charts show one series only.** If the task has several series, a pie is the wrong choice.
- **Switch Row/Column changes what the axis shows.** It swaps which header set becomes categories and which becomes the legend.
- **Notes and comments are different in Excel for Microsoft 365.** A note is the classic yellow sticky (Review > Notes > New Note). A comment is a threaded conversation (Review > Comments > New Comment). Older versions call the yellow sticky a comment.
- **A hyperlink needs both display text and an address.** Ctrl+K opens the same dialog as Insert > Links > Link.
- **Sparklines live in cells, not on top of them.** They need a data range and a location range.

## Timing

Inserting a chart or link takes 30 to 60 seconds. Chart edits take a little longer because you must find the element first. If you cannot find a chart command, right-click the chart element itself (an axis, a series, the title); the menu usually has it.

## Practice items

These 10 items are original, written for these notes. They are not taken from any SHL, IBM or Kenexa test. Ribbon paths are for Excel for Microsoft 365 and Excel 2016 or later on Windows.

**Item 1.** A1:B6 hold five product names and their sales. The task: "Insert a clustered column chart of A1:B6." After selecting A1:B6, which route?

- A. Insert > Sparklines > Column
- B. Insert > Charts > Insert Column or Bar Chart > Clustered Column
- C. Insert > Illustrations > SmartArt
- D. Insert > Tables > PivotTable

**Item 2.** A team wants to show how one month's budget is split across four departments, as shares of the whole. Which chart type fits best?

- A. Pie
- B. Line
- C. Stacked area
- D. Scatter

**Item 3.** A sheet shows monthly website visits for January to December. Which chart type shows the trend best?

- A. Pie
- B. Doughnut
- C. Radar
- D. Line

**Item 4.** A chart is selected. The task: "Show the value of each column on top of the column." Which route?

- A. Chart Design > Add Chart Element > Data Labels
- B. Chart Design > Data > Select Data
- C. Chart Design > Add Chart Element > Legend
- D. Insert > Text > Text Box, one per column

**Item 5.** A chart shows the months along the horizontal axis, with one coloured series per region. The task: "Show the regions along the axis and the months as the series instead." With the chart selected, which command?

- A. Chart Design > Chart Styles
- B. Chart Design > Type > Change Chart Type
- C. Chart Design > Data > Switch Row/Column
- D. Format > Arrange > Rotate

**Item 6.** The task: "Move the chart to its own chart sheet named Sales Chart." With the chart selected, which route?

- A. Cut the chart and paste it into a new blank sheet named Sales Chart
- B. Chart Design > Location > Move Chart, choose New sheet, type Sales Chart
- C. File > Save As, then name the file Sales Chart
- D. Home > Cells > Format > Move or Copy Sheet

**Item 7.** The task: "In A10, add a hyperlink to the address shown on the screen, with the text Policy page." With A10 selected, which route?

- A. Insert > Text > Text Box, then type the address
- B. Data > Queries & Connections > Edit Links
- C. Insert > Links > Link, then fill in Text to display and Address
- D. Formulas > Function Library > Lookup & Reference > ADDRESS

**Item 8.** In Excel for Microsoft 365, the task: "Add a note to C4 that says Check with finance. It does not need replies." Which route?

- A. Insert > Text > Header & Footer
- B. Review > Comments > New Comment
- C. Data > Data Tools > Data Validation > Input Message
- D. Review > Notes > New Note

**Item 9.** B2:M2 hold twelve monthly figures. The task: "Add a line sparkline in N2 for B2:M2." Which route?

- A. Insert > Sparklines > Line; Data Range B2:M2; Location Range N2
- B. Insert > Illustrations > Shapes > Line
- C. Home > Styles > Conditional Formatting > Data Bars
- D. Insert > Charts > Line, then resize it to fit N2

**Item 10.** The task: "Insert the copyright symbol © after the text in A1." Which route?

- A. Home > Font > Superscript
- B. Insert > Symbols > Symbol, then choose © and click Insert
- C. Insert > Illustrations > Icons
- D. Insert > Symbols > Equation

<details>
<summary>Answers and explanations, items 1 to 10</summary>

**Item 1: B.** Clustered Column is the first option under Insert Column or Bar Chart in the Charts group. *Why not A:* a sparkline is a tiny chart inside a cell, not a chart object.

**Item 2: A.** A pie shows the parts of a single whole, which is exactly a budget split. *Why not B:* lines show change over time. *Why not C:* stacked area also shows parts, but over time, and there is only one month here.

**Item 3: D.** A line chart is built for values over time, with months in order along the axis. *Why not A and B:* pie and doughnut charts show shares, and twelve slices are hard to read.

**Item 4: A.** Data Labels writes each value on its column. *Why not C:* the legend names the series; it does not show values. *Why not D:* text boxes would not update if the data changed.

**Item 5: C.** Switch Row/Column swaps which set of headers is the axis and which is the legend. *Why not B:* changing the chart type keeps the same rows and columns. *Why not A:* styles change colours and effects only.

**Item 6: B.** Move Chart with New sheet creates a chart sheet with the name you type. *Why not A:* that puts the chart on an ordinary worksheet, not a chart sheet. *Why not C:* that saves the whole workbook.

**Item 7: C.** The Link dialog (Ctrl+K) sets the display text and the target address together. *Why not D:* the ADDRESS function builds a cell reference as text; it does not create a link.

**Item 8: D.** In Excel for Microsoft 365, notes are the simple yellow stickies with no replies. *Why not B:* a New Comment starts a threaded conversation that others can reply to, which the task says is not needed. *Why not C:* an input message appears while the cell is selected, but it is part of Data Validation, not a note.

**Item 9: A.** Sparklines need a data range and a location range, both set in the Create Sparklines dialog. *Why not D:* a full line chart floats over the sheet; it is not a sparkline. *Why not C:* data bars are conditional formatting, not a line.

**Item 10: B.** The Symbol dialog lists ©, and Insert places it at the cursor. (While editing a cell, Alt+0169 on the number pad also works.) *Why not A:* superscript changes the size and position of text you already typed.

</details>

## Score yourself

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer | B | A | D | A | C | B | C | D | A | B |

- **9 to 10:** charts and inserts are under control.
- **6 to 8:** check whether your misses were chart choice (items 2 and 3) or chart tools (items 4 to 6). Practise the chart tools with a real chart.
- **5 or fewer:** make one chart in Excel and use every button on Chart Design once. Then walk the Insert tab group by group.

## Next step

Practise chart and insert tasks against the clock with the [free Kenexa Prove It style Excel practice test on PrepClubs](https://prepclubs.com/free-practice-tests/kenexa-prove-it?utm_source=github&utm_medium=referral&utm_campaign=study-notes&utm_content=kenexa-prove-it-excel), then come back to the traps list for anything you missed.

---

<!-- nav:bottom -->← Previous: [Data tools and PivotTables](data-tools-and-pivottables.md) | Next: [Page layout and printing](page-layout-and-printing.md) → | [Back to contents](../../README.md#contents)<!-- /nav:bottom -->
