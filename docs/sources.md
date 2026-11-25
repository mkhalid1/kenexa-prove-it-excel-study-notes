<!-- nav:top -->
[Contents](../README.md#contents) · Previous: [Glossary](glossary.md)
<!-- /nav:top -->

# Sources

Every fact in these notes about the test itself comes from the publisher (SHL, and IBM before it) or from an employer's own page. Each source below was checked live on 24 November 2026. If something has changed, please [open an issue](https://github.com/mkhalid1/kenexa-prove-it-excel-study-notes/issues).

## Publisher: SHL (IBM Kenexa catalog)

SHL took over delivery of the IBM Kenexa assessments in 2020 and keeps a separate product catalog for IBM Kenexa customers. Each Excel test has its own page there.

| Source | Used for |
|---|---|
| [SHL press release: SHL partners with IBM for Kenexa talent assessments, 9 January 2020](https://www.shl.com/about/news-and-events/press-releases/shl-partners-with-ibm-for-kenexa-talent-assessments/) | SHL now provides the IBM Kenexa assessment content through its Talent Central platform |
| [SHL Product Catalog (IBM Kenexa Customers)](https://www.shl.com/c/global/ibm-kenexa-catalog/) | The list of Excel tests: Excel 2003, 2007, 2010, 2013, 2016 and 2019 in Normal User, Power User and Whole Test forms, timed and untimed versions, tutorials, French Canadian versions, Excel 365, Excel 365 Essentials, MS Excel Simulation and MS Excel (multi-choice) |
| [Microsoft Excel 2016: Normal User](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34277-microsoft-excel-2016-normal-user/) | What the Normal User test is for and what it covers: clerical users who edit, develop and create workbooks; formatting cells, navigation, formulas and the overall appearance of the sheet. Languages: English (UK), English (US), French (CA) |
| [Microsoft Excel 2016: Normal User (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34305-microsoft-excel-2016-normal-user-%5Btimed%5D/) | Time limit of 45 minutes for the timed Normal User test |
| [Microsoft Excel 2016: Power User](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34298-microsoft-excel-2016-power-user/) | What the Power User test is for: separating limited users from those who know the full functionality; main topics advanced formatting and formula writing |
| [Microsoft Excel 2016: Power User (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34309-microsoft-excel-2016-power-user-%5Btimed%5D/) | Time limit of 60 minutes for the timed Power User test |
| [Microsoft Excel 2016: Whole Test (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34311-microsoft-excel-2016-whole-test-%5Btimed%5D/) | The Whole Test combines Normal User and Power User, time limit of 75 minutes |
| [Microsoft Excel 2013: Normal User (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34281-microsoft-excel-2013-normal-user-%5Btimed%5D/), [Power User (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34333-microsoft-excel-2013-power-user-%5Btimed%5D/), [Whole Test (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34330-microsoft-excel-2013-whole-test-%5Btimed%5D/) | The same 45, 60 and 75 minute limits on the 2013 versions |
| [Microsoft Excel 2010: Normal User (Timed)](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34307-microsoft-excel-2010-normal-user-%5Btimed%5D/) | The same 45 minute limit on the 2010 version |
| [Microsoft Excel 2016 Tutorial](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34288-microsoft-excel-2016-tutorial/) | A tutorial product exists alongside the tests |
| [Microsoft Excel 365](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34520-microsoft-excel-365/) and [Excel 365: Essentials](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34521-microsoft-excel-365-essentials/) | Both evaluate the ability to perform operations in a simulated environment of MS Excel |
| [MS Excel Simulation](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34515-ms-excel-simulation/) | A simulation-based Excel test |
| [MS Excel](https://www.shl.com/c/global/ibm-kenexa-catalog/view/34723-ms-excel/) | A multi-choice Excel test, covering maintaining, organising, analysing and presenting numeric data |

## Publisher: IBM

| Source | Used for |
|---|---|
| [IBM: Kenexa acquisition FAQ for business partners, December 2012 (PDF)](https://public.dhe.ibm.com/partnerworld/pub/Kenexa_Acquisition_FAQs_-_BPs_-_Dec_2012.pdf) | IBM completed its acquisition of Kenexa on 4 December 2012 |
| [IBM Support: Prove It! Migration to Assess, overview](https://www.ibm.com/support/pages/prove-it-migration-assess-overview) | The standalone Prove It! product reached end of life and its content moved to IBM Kenexa Assess |
| [IBM Support: Kenexa Assess on Cloud, test results](https://www.ibm.com/support/pages/node/564331) | IBM cannot give candidates their results; the company or recruiter that assigned the test holds them |

## Employers

| Source | Used for |
|---|---|
| [Southern Methodist University HR: Guidelines for reviewing a candidate's skills assessment results (PDF)](https://SMU.edu/-/media/Site/BusinessFinance/HR/pdf/Talent-Acquisition-and-Management/GuidelinesReviewingSkillsAssessments.pdf) | A real employer's guide to the Prove It! score report for the Excel 2007 Normal User test: 30 questions in that example, the fields on the report (questions correct, percent correct, percentile ranking, global average), the detail table (topic, type, level, time), the Basic, Intermediate and Advanced question levels, and how this employer reads 60 to 80 percent and above 80 percent |

## Search data

The questions in the [FAQ](faq.md) marked "asked on Google" come from the Google "People also ask" boxes for the searches "excel assessment test for job" and "what is the kenexa prove it test" (United States, English), pulled on 24 November 2026 with the DataForSEO SERP API.

## What is our own guidance

Anything not in the tables above is our own teaching: the methods, the traps, the timing advice, the study plans and all 28 practice items. Ribbon paths are written for Excel for Microsoft 365 and Excel 2016 or later on Windows, as `Tab > Group > Command`. Older versions put some commands in different places.

Every formula result in the practice items was checked by building the sheet and calculating it in a spreadsheet engine (the Python [formulas](https://pypi.org/project/formulas/) library, which evaluates Excel formulas) instead of working it out by hand. The script is in [tools/check_formulas.py](../tools/check_formulas.py).

The number of tasks on current Excel 2016, 2019 and 365 forms is **not published** on any SHL or IBM page we could find. Prep sites quote figures, but we do not repeat them as fact. The only official-adjacent number is the 30-question example in the SMU employer guide above, which is for the older Excel 2007 Normal User test.

## Not affiliated

These notes are independent and not affiliated with, endorsed by or sponsored by SHL, IBM, Kenexa or Microsoft. Kenexa and Prove It! are trademarks of their owners. Microsoft Excel is a trademark of Microsoft.

---

<!-- nav:bottom -->
← Previous: [Glossary](glossary.md) | [Back to contents](../README.md#contents)
<!-- /nav:bottom -->
