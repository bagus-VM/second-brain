"""Minimal stdlib xlsx reader: returns {sheet name: list of rows}.

No pandas, no openpyxl in this environment; an .xlsx is a zip of XML parts.
Cells carry either a shared-string index (t="s"), an inline string, a number,
or a formula result. Dates are stored as serial numbers and are left as numbers.
"""
import zipfile
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _shared_strings(z):
    try:
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
    except KeyError:
        return []
    return ["".join(t.text or "" for t in si.iter(NS + "t")) for si in root.findall(NS + "si")]


def _col_index(ref):
    n = 0
    for ch in ref:
        if ch.isalpha():
            n = n * 26 + ord(ch.upper()) - 64
        else:
            break
    return n - 1


def read_xlsx(path):
    z = zipfile.ZipFile(path)
    shared = _shared_strings(z)
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    targets = {r.get("Id"): r.get("Target").lstrip("/") for r in rels}
    sheets = {}
    for sh in wb.find(NS + "sheets"):
        name = sh.get("name")
        target = targets[sh.get(REL + "id")]
        if not target.startswith("xl/"):
            target = "xl/" + target
        rows = []
        for row in ET.fromstring(z.read(target)).iter(NS + "row"):
            cells = {}
            for c in row.findall(NS + "c"):
                v = c.find(NS + "v")
                t = c.get("t")
                if t == "s" and v is not None:
                    val = shared[int(v.text)]
                elif t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(NS + "t"))
                else:
                    val = v.text if v is not None else None
                cells[_col_index(c.get("r"))] = val
            rows.append([cells.get(i) for i in range(max(cells) + 1)] if cells else [])
        sheets[name] = rows
    return sheets


if __name__ == "__main__":
    import sys
    for p in sys.argv[1:]:
        for name, rows in read_xlsx(p).items():
            print(f"{p} :: sheet {name!r}: {len(rows)} rows, header {rows[0] if rows else None}")
