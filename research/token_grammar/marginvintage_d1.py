"""Summarize two saved original FINRA HTML responses; inputs not redistributed."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys

def load(path):
    raw=Path(path).read_bytes()
    rows={}
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>",raw.decode(),re.S|re.I):
        c=[re.sub("<[^>]+>","",v).strip() for v in re.findall(r"<td\b[^>]*>(.*?)</td>",row,re.S|re.I)]
        if len(c)==4 and re.fullmatch(r"[A-Z][a-z]{2}-\d\d",c[0]):
            rows[c[0]]=tuple(int(z.replace(",","")) for z in c[1:])
    return rows,hashlib.sha256(raw).hexdigest()

if __name__=="__main__":
    a,ha=load(sys.argv[1]);b,hb=load(sys.argv[2])
    ix=json.loads(Path(sys.argv[3]).read_text())[1:]
    assert all(c=="200" for _,c in ix)
    m=max(a,key=lambda k:datetime.strptime(k,"%b-%y"))
    n=max(b,key=lambda k:datetime.strptime(k,"%b-%y"))
    assert m==n=="May-21" and len(a)==len(b)==289
    print(json.dumps(dict(body_sha256=[ha,hb],index_months=len({t[:6] for t,c in ix}),
      table_rows=[len(a),len(b)],last_rows=[m,n],changed_common_rows=sum(a[k]!=b[k] for k in a.keys()&b.keys()),
      growth_pct=(a[m][0]/a["Apr-21"][0]-1)*100,ratio=a[m][0]/sum(a[m][1:])),sort_keys=True))
