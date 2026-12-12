from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
import csv, sys, json,io
inp=Path(sys.argv[1]); raw=inp.read_bytes()
assert sha256(raw).hexdigest()=="64eb0df9bfbc1bcc7de5658ace99a9b96d418ca3477a98beed2dbeb6fca95205"
data={r["effectiveDate"]:r for r in json.loads(raw)["refRates"]}
out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
for target,start,end in [("2019-05-31","2019-05-30","2019-06-03"),("2021-08-05","2021-08-04","2021-08-06")]:
    u="https://markets.newyorkfed.org/api/rates/secured/sofr/search.csv?"+urlencode({"startDate":start,"endDate":end})
    with urlopen(u,timeout=10) as f:
        assert f.geturl()==u
        b=f.read(20001)
    assert len(b)<=20000
    (out/(target+".csv")).write_bytes(b)
    rows=list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"))))
    assert len(rows)==3
    print(target,sha256(b).hexdigest(),json.dumps(rows),json.dumps(data[target]))
