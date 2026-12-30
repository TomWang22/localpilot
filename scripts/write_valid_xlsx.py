#!/usr/bin/env python3
"""Write a Numbers-importable synthetic XLSX. Does not open Numbers."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"


def write_valid_xlsx(path: Path, rows: list[list[str]], *, sheet_name: str = "Sheet1") -> None:
    workbook = Element("workbook", xmlns=NS)
    workbook.set("xmlns:r", REL_NS)
    sheets = SubElement(workbook, "sheets")
    SubElement(sheets, "sheet", name=sheet_name, sheetId="1", attrib={"r:id": "rId1"})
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
            (
                '<?xml version="1.0" encoding="UTF-8"?>'
                f'<Types xmlns="{CT_NS}">'
                '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                '<Default Extension="xml" ContentType="application/xml"/>'
                '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                "</Types>"
            ),
        )
        archive.writestr(
            "_rels/.rels",
            (
                '<?xml version="1.0" encoding="UTF-8"?>'
                f'<Relationships xmlns="{PKG_REL_NS}">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
                "</Relationships>"
            ),
        )
        archive.writestr(
            "xl/_rels/workbook.xml.rels",
            (
                '<?xml version="1.0" encoding="UTF-8"?>'
                f'<Relationships xmlns="{PKG_REL_NS}">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                "</Relationships>"
            ),
        )
        archive.writestr(
            "xl/workbook.xml",
            '<?xml version="1.0" encoding="UTF-8"?>' + tostring(workbook, encoding="unicode"),
        )
        archive.writestr(
            "xl/worksheets/sheet1.xml",
            '<?xml version="1.0" encoding="UTF-8"?>' + tostring(sheet, encoding="unicode"),
        )
        archive.writestr(
            "xl/styles.xml",
            (
                '<?xml version="1.0" encoding="UTF-8"?>'
                f'<styleSheet xmlns="{NS}">'
                '<fonts count="1"><font><sz val="12"/><name val="Helvetica"/></font></fonts>'
                '<fills count="1"><fill><patternFill patternType="none"/></fill></fills>'
                '<borders count="1"><border/></borders>'
                '<cellStyleXfs count="1"><xf/></cellStyleXfs>'
                '<cellXfs count="1"><xf/></cellXfs>'
                "</styleSheet>"
            ),
        )


def required_ooxml_parts(path: Path) -> list[str]:
    required = [
        "[Content_Types].xml",
        "_rels/.rels",
        "xl/workbook.xml",
        "xl/_rels/workbook.xml.rels",
        "xl/worksheets/sheet1.xml",
    ]
    with zipfile.ZipFile(path) as archive:
        names = set(archive.namelist())
        missing = [name for name in required if name not in names]
        content_types = archive.read("[Content_Types].xml").decode("utf-8", "replace")
    if "spreadsheetml.sheet.main+xml" not in content_types:
        missing.append("[Content_Types].xml spreadsheetml override")
    return missing


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    args = parser.parse_args()
    write_valid_xlsx(
        Path(args.path),
        [["item", "quantity", "location"], ["", "", ""]],
    )


if __name__ == "__main__":
    main()
