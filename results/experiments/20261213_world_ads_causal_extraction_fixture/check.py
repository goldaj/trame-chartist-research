import io
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from decimal import Decimal
import re

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
CELL = re.compile(r"([A-Z]+)([1-9][0-9]*)\Z")
ONE = timedelta(days=1)


def extract(stream, columns, rows, origin_utc):
    """Fixture: verified UTC publication dates and row dates supplied separately."""
    if len(set(columns.values())) != len(columns) or len(set(rows.values())) != len(rows):
        raise ValueError("ambiguous manifest")
    allowed = {k: v for k, v in columns.items() if v + ONE <= origin_utc}
    result = {d: {} for d in allowed.values()}
    for _, node in ET.iterparse(stream, events=("end",)):
        if node.tag == NS + "c":
            match = CELL.fullmatch(node.attrib.get("r", ""))
            if not match:
                raise ValueError("invalid cell reference")
            col, idx = match.groups()
            pub, ref = allowed.get(col), rows.get(int(idx))
            if pub is not None and ref is not None and ref <= pub:
                values = result[pub]
                if ref in values:
                    raise ValueError("duplicate eligible cell")
                children = node.findall(NS + "v")
                if len(children) != 1 or node.attrib.get("t", "n") != "n":
                    raise ValueError("expected one numeric value")
                value = Decimal(children[0].text or "")
                if not value.is_finite():
                    raise ValueError("nonfinite")
                values[ref] = value
            node.clear()
        elif node.tag == NS + "row":
            node.clear()
    return result


def compare(estimates, old, new):
    a, b = estimates[old], estimates[new]
    if not a or not b:
        return None
    r0, r1 = max(a), max(b)
    if r0 not in b:
        return None
    return b[r0] - a[r0], b[r1] - b[r0]


def run():
    d = date.fromisoformat
    old, new, future = map(d, ("2021-12-27", "2021-12-30", "2022-01-03"))
    r0, r1 = map(d, ("2021-12-24", "2021-12-29"))
    cols = dict(A=old, B=new, C=future)
    rows = {1: r0, 2: r1, 3: future}
    cells = {"A1":"-1", "B1":"-2", "B2":"-1.5", "C1":"99", "B3":"101"}
    def play(table, t=d("2021-12-31"), manifest=cols, extra=""):
        xml = '<worksheet xmlns="' + NS[1:-1] + '"><sheetData><row>'
        xml += ''.join(f'<c r="{k}"><v>{v}</v></c>' for k,v in table.items())
        xml += extra + '</row></sheetData></worksheet>'
        return extract(io.BytesIO(xml.encode()), manifest, rows, t)
    out = play(cells)
    assert out == {old:{r0:Decimal("-1")}, new:{r0:Decimal("-2"),r1:Decimal("-1.5")}}
    assert compare(out, old, new) == (Decimal("-1"),Decimal(".5"))
    assert play(dict(cells,C1="INVALID")) == out
    assert play(dict(cells,B3="INVALID")) == out
    for table, extra in [(cells,'<c r="A1"><v>9</v></c>'), (dict(cells,A1="NaN"),"")]:
        try:
            play(table,extra=extra)
        except ValueError:
            pass
        else:
            raise AssertionError("fail-closed check failed")
    assert compare(play({k:v for k,v in cells.items() if k != "B1"}),old,new) is None
    assert out[new][r0] != out[old][r0]
    assert new not in play(cells,new)
    advanced = play(cells,new,dict(cols,B=new-ONE))
    assert new-ONE in advanced and advanced[new-ONE][r1] == Decimal("-1.5")
    print("7 assertions groups pass; 2 causal editions; old=-1, revised=-2, latest=-1.5; revision=-1, displacement=+0.5")
if __name__ == "__main__":
    run()

