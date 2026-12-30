"""Minimal XLSX writer for synthetic capability fixtures. Tests only."""

from __future__ import annotations

import zipfile
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def write_xlsx(path: Path, rows: list[list[str]]) -> None:
    workbook = Element("workbook", xmlns=NS)
    sheets = SubElement(workbook, "sheets")
    SubElement(sheets, "sheet", name="Sheet1", sheetId="1")
    sheet = Element("worksheet", xmlns=NS)
    data = SubElement(sheet, "sheetData")
    for r_idx, row in enumerate(rows, start=1):
        row_el = SubElement(data, "row", r=str(r_idx))
        for c_idx, value in enumerate(row, start=1):
            if value == "":
                continue
            ref = f"{chr(64 + c_idx)}{r_idx}"
            cell = SubElement(row_el, "c", r=ref, t="inlineStr")
            is_el = SubElement(cell, "is")
            t_el = SubElement(is_el, "t")
            t_el.text = value
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(
            "[Content_Types].xml",
            """<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"></Types>""",
        )
        archive.writestr("xl/workbook.xml", tostring(workbook, encoding="unicode"))
        archive.writestr("xl/worksheets/sheet1.xml", tostring(sheet, encoding="unicode"))
