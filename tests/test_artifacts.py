"""Offline package regressions; never print employee records or evaluate formulas."""

from __future__ import annotations

import io
import json
from pathlib import Path
import subprocess
import unittest
import zipfile

from defusedxml.ElementTree import fromstring
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
BASE = "3c67d3c6c999ba45d360f42041615705439cc4f5"
PBIX = "Employee Insights Dashboard .pbix"
SALARY_CARD = "eac3b78173d10e8e2b99"
SALARY_CHART = "b498e00ad1950e7a4813"
TENURE_SLICERS = {"a58ca60606c6894eb4e5", "d361e91b00e100300872", "b60b6263d5360ae4e751"}
CHANGED = TENURE_SLICERS | {SALARY_CARD, SALARY_CHART}


def original_bytes(filename: str) -> bytes:
    """Read the pinned Git blob without checking out or mutating any files."""
    return subprocess.run(
        ["git", "show", f"{BASE}:{filename}"], cwd=ROOT, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
    ).stdout


def report_layout(package: zipfile.ZipFile) -> dict:
    """Decode only the exposed report definition, not its embedded model."""
    return json.loads(package.read("Report/Layout").decode("utf-16-le"))


def visual_map(layout: dict) -> dict:
    """Index visual definitions by their stable report IDs."""
    return {
        json.loads(visual["config"])["name"]: visual
        for section in layout["sections"] for visual in section["visualContainers"]
    }


class EmployeeArtifactTests(unittest.TestCase):
    """Integration assertions on real packages and a read-only workbook schema."""

    def test_original_and_current_packages_have_valid_crc_and_safe_xml(self) -> None:
        for filename in (PBIX, "Employees.xlsx"):
            for raw in (original_bytes(filename), (ROOT / filename).read_bytes()):
                with self.subTest(filename=filename), zipfile.ZipFile(io.BytesIO(raw)) as package:
                    self.assertIsNone(package.testzip())
                    self.assertEqual(len(package.namelist()), len(set(package.namelist())))
                    for name in package.namelist():
                        if name.endswith((".xml", ".rels")):
                            self.assertIsNotNone(fromstring(package.read(name)))

    def test_pbix_preserves_every_member_and_embedded_model(self) -> None:
        with zipfile.ZipFile(io.BytesIO(original_bytes(PBIX))) as original:
            with zipfile.ZipFile(ROOT / PBIX) as current:
                self.assertEqual(current.namelist(), original.namelist())
                for name in original.namelist():
                    if name != "Report/Layout":
                        self.assertTrue(current.read(name) == original.read(name), f"Changed member: {name}")

    def test_monthly_salary_card_averages_monthly_not_annual_salary(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visual = visual_map(report_layout(package))[SALARY_CARD]
        config = json.loads(visual["config"])
        query = config["singleVisual"]["prototypeQuery"]

        self.assertEqual(query["Select"][0]["Aggregation"]["Expression"]["Column"]["Property"], "Monthly Salary")
        self.assertEqual(query["Select"][0]["Aggregation"]["Function"], 1)
        self.assertEqual(query["Select"][0]["Name"], "Avg(EmpTable.Monthly Salary)")
        self.assertNotIn("Annual Salary", visual["config"])
        self.assertEqual(config["singleVisual"]["projections"]["Values"][0]["queryRef"], "Avg(EmpTable.Monthly Salary)")
        self.assertEqual(query["OrderBy"][0]["Expression"]["Aggregation"]["Expression"]["Column"]["Property"], "Monthly Salary")

    def test_tenure_and_salary_titles_match_their_actual_bindings(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visuals = visual_map(report_layout(package))
        for name in TENURE_SLICERS:
            config = json.loads(visuals[name]["config"])
            title = config["singleVisual"]["vcObjects"]["title"][0]["properties"]["text"]
            self.assertEqual(title["expr"]["Literal"]["Value"], "'Tenure (years)'")
        config = json.loads(visuals[SALARY_CHART]["config"])
        title = config["singleVisual"]["vcObjects"]["title"][0]["properties"]["text"]
        self.assertEqual(title["expr"]["Literal"]["Value"], "'Avg Monthly Salary by Department'")

    def test_department_salary_config_axis_has_monthly_salary_units(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visual = visual_map(report_layout(package))[SALARY_CHART]
        config = json.loads(visual["config"])
        title = config["singleVisual"]["objects"]["valueAxis"][0]["properties"]["titleText"]
        self.assertEqual(title["expr"]["Literal"]["Value"], "'Avg Monthly Salary'")

    def test_department_salary_transform_axis_has_monthly_salary_units(self) -> None:
        with zipfile.ZipFile(ROOT / PBIX) as package:
            visual = visual_map(report_layout(package))[SALARY_CHART]
        transform = json.loads(visual["dataTransforms"])
        title = transform["objects"]["valueAxis"][0]["properties"]["titleText"]
        self.assertEqual(title["expr"]["Literal"]["Value"], "'Avg Monthly Salary'")

    def test_report_changes_are_limited_to_identified_configs(self) -> None:
        with zipfile.ZipFile(io.BytesIO(original_bytes(PBIX))) as original:
            before = report_layout(original)
        with zipfile.ZipFile(ROOT / PBIX) as current:
            after = report_layout(current)
        before_visuals, after_visuals = visual_map(before), visual_map(after)
        self.assertEqual(set(after_visuals), set(before_visuals))
        for name in CHANGED:
            old_config = json.loads(before_visuals[name]["config"])
            new_config = json.loads(after_visuals[name]["config"])
            old_visual, new_visual = old_config["singleVisual"], new_config["singleVisual"]
            if name == SALARY_CARD:
                old_visual["projections"]["Values"][0]["queryRef"] = new_visual["projections"]["Values"][0]["queryRef"]
                old_query, new_query = old_visual["prototypeQuery"], new_visual["prototypeQuery"]
                old_select, new_select = old_query["Select"][0], new_query["Select"][0]
                old_select["Aggregation"]["Expression"]["Column"]["Property"] = new_select["Aggregation"]["Expression"]["Column"]["Property"]
                for key in ("Name", "NativeReferenceName"):
                    old_select[key] = new_select[key]
                old_sort = old_query["OrderBy"][0]["Expression"]["Aggregation"]["Expression"]["Column"]
                new_sort = new_query["OrderBy"][0]["Expression"]["Aggregation"]["Expression"]["Column"]
                old_sort["Property"] = new_sort["Property"]
            else:
                old_title = old_visual["vcObjects"]["title"][0]["properties"]["text"]["expr"]["Literal"]
                new_title = new_visual["vcObjects"]["title"][0]["properties"]["text"]["expr"]["Literal"]
                old_title["Value"] = new_title["Value"]
            if name == SALARY_CHART:
                old_axis = old_visual["objects"]["valueAxis"][0]["properties"]["titleText"]["expr"]["Literal"]
                new_axis = new_visual["objects"]["valueAxis"][0]["properties"]["titleText"]["expr"]["Literal"]
                old_axis["Value"] = new_axis["Value"]
            self.assertEqual(old_config, new_config, f"Unrelated config change: {name}")
            before_visuals[name]["config"] = after_visuals[name]["config"]
        old_transform = json.loads(before_visuals[SALARY_CHART]["dataTransforms"])
        new_transform = json.loads(after_visuals[SALARY_CHART]["dataTransforms"])
        old_axis = old_transform["objects"]["valueAxis"][0]["properties"]["titleText"]["expr"]["Literal"]
        new_axis = new_transform["objects"]["valueAxis"][0]["properties"]["titleText"]["expr"]["Literal"]
        old_axis["Value"] = new_axis["Value"]
        self.assertEqual(old_transform, new_transform, "Unrelated transform content changed")
        before_visuals[SALARY_CHART]["dataTransforms"] = after_visuals[SALARY_CHART]["dataTransforms"]
        self.assertTrue(before == after, "Unrelated layout, filters, geometry or visuals changed")

    def test_original_workbook_is_unchanged_and_read_without_macros(self) -> None:
        self.assertTrue((ROOT / "Employees.xlsx").read_bytes() == original_bytes("Employees.xlsx"))
        workbook = load_workbook(ROOT / "Employees.xlsx", read_only=True, data_only=False, keep_links=False)
        try:
            sheet = workbook.worksheets[0]
            headers = [cell.value for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
            formula = sheet["F2"].value
        finally:
            workbook.close()
        self.assertEqual(headers, [
            "No", "First Name", "Last Name", "Gender", "Start Date", "Years", "Department",
            "Country", "Center", "Monthly Salary", "Annual Salary", "Job Rate", "Sick Leaves",
            "Unpaid Leaves", "Overtime Hours",
        ])
        self.assertEqual(formula, '=DATEDIF(EmpTable[[#This Row],[Start Date]],TODAY(),"Y")')

    def test_fake_recording_is_removed_instead_of_advertised(self) -> None:
        self.assertFalse((ROOT / "Video to interactive Dashboard.mp4").exists())
        self.assertIn("No verified recording", (ROOT / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
