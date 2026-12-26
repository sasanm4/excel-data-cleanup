# Excel Templates

Ready-to-use CSV templates (open in Excel, Google Sheets, or LibreOffice, then Save As .xlsx). Sample rows are synthetic.

| Template | Use |
|---|---|
| `budget_template.csv` | Monthly planned vs actual by category, with difference formulas |
| `project_tracker.csv` | Tasks, owners, status, priority, dates, % complete |

## Useful formulas

- Totals: `=SUM(D2:D20)`
- Conditional total: `=SUMIF(C2:C20,"Expense",E2:E20)`
- Count by status: `=COUNTIF(D2:D20,"In Progress")`
- Lookup: `=XLOOKUP(A2,Sheet2!A:A,Sheet2!B:B,"Not found")`
- Clean text: `=TRIM(CLEAN(A2))`, proper case: `=PROPER(A2)`
- Remove duplicates: Data → Remove Duplicates (work on a copy)
- Split names/emails: Data → Text to Columns, or `=TEXTBEFORE(A2,"@")`

Need a custom workbook, dashboard, or cleanup? See [github.com/sasanm4](https://github.com/sasanm4) — Written Geek Help Delivered.
