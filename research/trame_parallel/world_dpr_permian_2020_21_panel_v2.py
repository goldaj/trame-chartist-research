"""Extend the pinned Permian panel, preserving every old edition."""
import json
from pathlib import Path
from hashlib import sha256
from datetime import datetime
root=Path("experiments-local")
p=root/"world_dpr_permian_2019_replay/panel.json"
original=sha256(p.read_bytes()).hexdigest()
assert original=="d606f2932d52a984a373041fa67ea4712746a82b78ee96dd7e1bd6741ef20ec0"
out=json.loads(p.read_text())["panel"]
groups=[("2020_start","a.json"),("2020_end","a.json"),("2020_row_header","v2a.json"),("2021_start","a.json"),("2021_end","a.json")]
rows={};pairs={}
for g,kf in groups:
    p=root/("world_dpr_permian_"+g)
    x=json.loads((p/kf).read_text())
    for k,v in x["editions"].items():
        if not v["verified"] or k<"2020_01":continue
        pin=v["sha256"]
        assert sha256((p/"sources"/(k+".html")).read_bytes()).hexdigest()==pin
        if k in rows:assert {key:p for key,p in rows[k].items() if key!="label_tag"}=={key:p for key,p in v.items() if key!="label_tag"}
        rows[k]=v
    for v in x["overlap"]:
        k=v["new"]; assert k not in pairs or pairs[k]==v["revision"]
        pairs[k]=v["revision"]
j=rows["2021_06"]
assert j["sha256"]=="ec9e4d489c7cbf58e5b1ae3695ae561928b25bd9bad6e2fa136f44253184317f" and j["release"]=="2021-06-14"
assert j["h1_gated"]=="2021-06-15T06:00:00Z" and j["d1_gated"]=="2021-06-16T00:00:00Z"
assert sha256((root/"world_dpr_permian_june_2021_clock/june.pdf").read_bytes()).hexdigest()=="ba3b0b17734383262ce5a887b0454250dceb449f3d9ee71389554e8572674ae3"
assert "2021_06" not in pairs
pairs["2021_06"]=18
assert sorted(rows)==[f"{y}_{m:02d}" for y in (2020,2021) for m in range(1,13)]
for k,v in sorted(rows.items()):
    d,h,j=[datetime.fromisoformat(v[key].rstrip('Z')) for key in ("release","h1_gated","d1_gated")]
    assert d<h<j and d.strftime('%Y_%m')==k
    out.append(dict(id=k,release=v["release"],h1=v["h1_gated"],d1=v["d1_gated"],sha256=v["sha256"],
                    url=v["url"],revision=pairs[k],projected_sign=v["printed_sign"]))
assert len(out)==84
print(json.dumps(dict(panel=out,previous_sha256=original,extension=24,fit=False),indent=2,sort_keys=True))

