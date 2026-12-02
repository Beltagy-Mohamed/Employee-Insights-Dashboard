# Employee report: metric and refresh contract

## Auditable report-definition changes

`Employee Insights Dashboard .pbix` is a ZIP package. Only UTF-16LE JSON member `Report/Layout` was edited. Every other member, including `DataModel`, `SecurityBindings`, linguistic schema and report resources, remains byte-identical to the pinned original. All pages, visual IDs, geometry and filters remain present. This preservation is not proof of native compatibility or data-publication permission.

| Location / visual ID | Definition after correction | Validation requirement |
| --- | --- | --- |
| Salary / `eac3b78173d10e8e2b99` | `EmpTable.Monthly Salary`, Average (`Function: 1`), query reference `Avg(EmpTable.Monthly Salary)`; monthly title retained | Compare with overview monthly card under identical slicers and interactions |
| Overview / `b498e00ad1950e7a4813` | Existing average-monthly-salary binding retained; chart title is `Avg Monthly Salary by Department`; both config and cached-transform value-axis titles are `Avg Monthly Salary` | Existing Top-N ranks by **SUM of Monthly Salary**, not by the displayed average; this filter was preserved, not redefined |
| Three `EmpTable.Years` slicers | Existing column retained; visible label corrected to `Tenure (years)` | Check workbook/model calculation date |

Illustrative formula semantics, **not a newly exported model measure**:

```dax
Average Monthly Salary = AVERAGE(EmpTable[Monthly Salary])
```

Non-sensitive arithmetic example only (not employee data): monthly values 100 and 200 average to 150; annual values 1200 and 2400 average to 1800. A monthly card must select the monthly column rather than display the annual average under a monthly label. This example is not proof that the committed workbook satisfies that ratio.

## Native check actually performed

On December 2, 2026, installed Power BI Desktop (Windows package version `2.160.1151.0`) loaded the pre-axis-correction PBIX (SHA-256 `68517e28502a511ee071b24b84fed18f7e07c266d04a8a6aa2c5ffbb5298d0a1`) in its local native engine. The already-installed managed ADOMD client executed boolean DAX checks that `AVERAGE(EmpTable[Monthly Salary])` and `AVERAGE(EmpTable[Annual Salary])` are supported without errors. Only boolean results were logged, not salaries or person-level rows. No source refresh was requested. The validation instance was closed without saving; matching before/after SHA-256 confirmed that package was unchanged.

The subsequent two-axis-title correction produces SHA-256 `62299749dada49400ecbd50ace79e6dc88a08334ec878f076a7e218651454567`. Its imported `DataModel` is byte-identical (SHA-256 `4fada8c4b2e78e737436407a1dc87e03b27220f333df1af75d61213c23dc62b1`); no fresh native run is claimed for this package. The earlier result is a native **model-load/expression smoke pass**, not a visual-render or numerical-reconciliation pass.

During Builder remediation, a read-only process check found no running Power BI Desktop process/window. No existing report session was available for noninterfering read-only UI inspection. The Builder did not launch/activate a new UI session, close any application or export a screenshot/value. Installed Desktop is available, but actual chart rendering and operator-safe visual acceptance remain **NOT VERIFIED**, separately from the mandatory package correction.

## Recorded owner authorization and evidence boundary

On December 2, 2026, the owner expressly confirmed the right to publish the existing Employee and Sales artifacts, including personal/customer data if real (workspace `authorization-addendum.md`, existing-BI decision; also recorded in `spec.md`). That owner authorization is recorded; an owner publication decision is **not pending**. It is not independently verified dataset/media provenance, a license grant, proof of synthetic data, anonymization or a privacy certification. Currency and business-definition uncertainties remain unchanged. No new person-level extract or screenshot is authorized by this documentation; the confirmation concerns the existing artifacts.

## Native report-render / refresh procedure — required, not completed

1. Retain the recorded owner authorization for the existing artifacts and separately establish authorized source access and provenance evidence. Make a local working copy; do not auto-upload or expose person-level data in a new screen recording. Owner confirmation does not complete the engineering/review checks below.
2. Open the corrected PBIX in the installed Power BI Desktop. Confirm there is no repair/security-binding dialog and that all three report pages and visuals load. The original `SecurityBindings` member was deliberately preserved; do not delete it to conceal an opening error. Record the application version and actual outcome.
3. In **Transform data → Data source settings**, inspect the existing source and privacy settings. Redirect only the expected workbook source to an authorized local workbook. Do not invent a source path, credentials, gateway or refresh schedule. No portable source-path parameter has been created or verified.
4. Review the complete Power Query steps, schema/type conversions, row exclusions, relationships and DAX before refresh. Export a sanitized model/query definition separately only after checking it for paths, credentials and person-level literals. The exposed visual expressions above are not a full model export.
5. In an authorized workbook copy, recalculate the `TODAY()`-dependent tenure formulas with a recorded as-of date, save, then refresh Power BI. openpyxl does not calculate Excel formulas. Resolve missing sources/types/credentials rather than silently replacing data.
6. Clear filters, then apply identical country, center, gender, department, tenure and other slicers on both pages. Reconcile monthly averages, annual averages, nonblank-ID counts, distinct-ID counts and null/duplicate handling against the approved input. Repeat with a small department filter and an empty-result filter. Check card interactions, number formats and monthly/annual units.
7. Use a separate scratch report with explicitly synthetic non-sensitive rows (for example the arithmetic values above) for shareable acceptance evidence. Do not merge invented rows into the original model or present them as observed business results.
8. Only after those checks record a verified refresh time and aggregate-only reconciliation. Inspect imported fields and separately review/redact any new screenshot/demo; the authorization is not a claim of anonymization. No such refresh, screenshot or independent privacy certification is claimed here. Coordinator review and fresh Critic confirmation are still required before publication.

## Release blockers

- Native imported-model load and monthly/annual-average expression support: **verified by earlier boolean smoke checks only**, before the two-title correction; unchanged model bytes do not prove final visual rendering.
- Report visual reopening/rendering, successful source refresh, independently reconciled totals and refreshed figures: **NOT verified**.
- Owner authorization to publish the existing artifacts, including personal/customer data if real: **confirmed December 2, 2026**, not awaiting an owner decision. Independent source/media-rights or license evidence, acquisition date, real/synthetic status and anonymization: **unknown or not established**.
- Full Power Query/DAX/relationship export, source-path portability, formula recalc date and independent metric reconciliation: **not established**.

The broken two-byte video was removed, not replaced. There is no verified recording or safe current screenshot in this repository. These are explicit limitations, not completed future deliverables.
