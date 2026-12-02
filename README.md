# Employee Insights Dashboard

A Power BI portfolio report exploring employee counts, department/country/center distribution, salary, leave and employer tenure. It is a descriptive snapshot, not an attrition model or a decision-ready compensation study.

## Deliverables and verification status

- `Employee Insights Dashboard .pbix`: existing three-page report; its embedded model and every archive member are preserved. The Salary-page monthly card now selects **Average of Monthly Salary**, including its projection and sort expression, instead of Annual Salary.
- `Employees.xlsx`: existing source workbook, unchanged. It contains person-level fields. The owner confirmed publication rights for the existing artifacts, including personal data if real; this is not independent provenance/privacy certification (see below).
- `tests/test_artifacts.py`: offline ZIP/CRC, XML, report-binding, preservation and read-only workbook-schema checks. These checks do not open Power BI or recalculate its data.
- `docs/VALIDATION.md`: sanitized metric definitions, lineage gaps, refresh procedure and manual acceptance checks.

Native model loading and boolean monthly/annual-average expression smoke checks passed using the installed Power BI Desktop engine before the subsequent two-axis-title correction; the embedded model is unchanged. No fresh native run is claimed for the final package. **Report visual reopening/rendering, source refresh, independently reconciled totals and refreshed figures are NOT verified.** Package validation and narrow native queries are not a complete application/refresh pass. Cached data were preserved, not refreshed.

**No verified recording is available.** The former `Video to interactive Dashboard.mp4` contained only two newline bytes and has been removed. No replacement recording, fabricated screenshot or public interactive demo is claimed. To inspect the report, use an authorized local copy in Power BI Desktop after the data-rights review below.

## Implemented scope and limitations

The exposed report definitions include averages of monthly/annual salary, employee counts, leave/overtime aggregates and categorical slicers. The monthly card on the Salary page and the department-salary chart's title plus both value-axis title definitions were corrected; tenure slicers now say **Tenure (years)**. The department chart displays average monthly salary, but its preserved Top-N filter ranks by **summed** monthly salary, not by the average. Other report definitions and filters were preserved, not certified.

The workbook's `Years` formula uses `DATEDIF(Start Date, TODAY(), "Y")`: completed years since the employer start date at workbook recalculation time. It is **not total professional experience**. A cached PBIX import can reflect an earlier calculation date. There is no inspected age or exit/status field supporting age-group or retention-rate claims. Job-role analytics, attrition, pay equity and causal HR outcomes are not established by this package review.

### Data dictionary (schema only; no employee examples)

Intended grain: one employee snapshot row; uniqueness and completeness of `No` require native/source reconciliation.

| Field(s) | Meaning and unit | Qualification |
| --- | --- | --- |
| `No` | Source identifier; count of nonblank IDs counts rows, not necessarily unique people | Validate duplicates and blanks |
| `First Name`, `Last Name` | Person-name fields | Sensitive; unnecessary for public evidence |
| `Gender`, `Department`, `Country`, `Center` | Recorded categories | Category coverage/definitions not independently validated |
| `Start Date`, `Years` | Employer start date and completed tenure years | Formula is time-dependent; not retention history |
| `Monthly Salary` | Currency units per month; card uses arithmetic average over nonblank values | Currency, gross/net basis and pay coverage unknown |
| `Annual Salary` | Source column labeled currency units per year | Do not assume a verified 12× relationship or recompute from the label alone |
| `Job Rate` | Recorded rating | Scale and comparability unknown |
| `Sick Leaves`, `Unpaid Leaves`, `Overtime Hours` | Source leave/overtime fields | Leave unit, reporting window and overtime coverage require source confirmation |

`Start Year` appears in a report binding, but is not a separate workbook header. Its model derivation must be inspected in Power BI; no full Power Query/DAX/model export is claimed here.

## Source, rights and lineage

On December 2, 2026, the owner expressly confirmed the right to publish the existing Employee and Sales artifacts, including personal/customer data if real, as recorded in the workspace authorization addendum and spec. This owner decision is **not pending**; it is not independently verified provenance, a license grant, proof of synthetic data or a privacy certification. Original dataset publisher/URL, acquisition date, independent license/permission evidence, real-versus-synthetic status and any anonymization process remain **unknown**. Public repository access is not evidence of data rights. No anonymization is claimed to have been performed. Workbook names, compensation, leave and ratings can be sensitive; imported records can also remain inside a PBIX even when a visual hides them.

Known artifact chain: the committed workbook exposes the schema above; the report binds to a table named `EmpTable`; the PBIX contains an opaque imported `DataModel`. The complete import query, transformations, relationships, credential needs, source path and last successful refresh are not established by the layout. Full lineage review remains outstanding; coordinator publication and fresh Critic confirmation are separate from the recorded owner authorization. No personal records have been added to this README or the tests.

Retain the recorded owner authorization and its limited evidentiary status; inspect both the workbook and imported model and complete coordinator review before publication. New extracts/screenshots or a minimized public copy require separate review. Merely removing names from a visible chart does not sanitize an embedded model, and owner confirmation does not establish successful refresh or reconciled figures.

## Reproduce the offline checks

Python 3.10+ and Git are needed; the pinned original commit must remain in Git history. Use an isolated environment, not a global install:

```powershell
python -m venv .venv-bi
./.venv-bi/Scripts/python.exe -m pip install -r requirements-validation.txt
./.venv-bi/Scripts/python.exe -I -B -m unittest discover -s tests -v
```

The tests compare package members with commit `3c67d3c6c999ba45d360f42041615705439cc4f5`, retain the original workbook byte-for-byte and read only its headers and a tenure formula using openpyxl read-only mode. They do not run macros, evaluate formulas, decode the model or print employee rows. See [native validation and refresh instructions](docs/VALIDATION.md) before treating any displayed number as reconciled.

