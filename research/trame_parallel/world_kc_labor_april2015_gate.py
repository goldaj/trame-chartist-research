import hashlib,json,subprocess,sys
from pathlib import Path
from urllib.request import urlopen
URL="https://www.kansascityfed.org/documents/4392/lmci_041315_.pdf"
p=Path(sys.argv[1])
if not p.exists():
    with urlopen(URL,timeout=8) as f:
        b=f.read(4_000_001)
    assert len(b)<=4_000_000 and b.startswith(b"%PDF-")
    p.write_bytes(b)
b=p.read_bytes()
t=subprocess.check_output(["pdftotext",str(p),"-"],encoding="utf-8")
assert "April 8, 2015" in t and "-0.330" in t and "-0.262" in t and "0.92" in t
print(json.dumps(dict(bulletin_date="2015-04-08", earliest_safe_utc="2015-04-09T05:00:00Z", hour_verified=False, february_level_reprinted=-0.330, march_level=-0.262, march_momentum=0.92, sha256=hashlib.sha256(b).hexdigest(),source=URL),sort_keys=True,indent=2))
