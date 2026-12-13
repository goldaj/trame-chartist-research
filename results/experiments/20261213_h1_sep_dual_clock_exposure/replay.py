from datetime import datetime,timezone
from pathlib import Path
import numpy as np
import hashlib,json,sys
def get(s):return int(datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
def main(ref,reg):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as g:
        t=g["t"]; k=(t>=get("2020-01-01T00:00:00Z"))&(t<get("2021-01-01T00:00:00Z"))
        t,y,c,p=(g[f][k] for f in ("t","y","cut","prior"))
    assert len(t)==8760
    o=t-3600
    docs=[r for r in json.loads(Path(reg).read_text())["quarterly"] if r.get("full")]
    assert len(docs)==3
    A=[get(r["table1"]) for r in docs]; B=[get(r["full"]) for r in docs]
    def support(v):
        return np.logical_or.reduce([(o>a)&(o<=a+24*3600) for a in v])
    a=support(A);b=support(B)
    correct=(c>p)==(y==1)
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[correct].sum());table={}
    for n,z in (("summary",a),("details",b),("union",a|b),("detail_unique",b&~a)):
        e=z&~correct
        table[n]=dict(n=int(z.sum()),errors=int(e.sum()),perfect=base+float(w[e].sum()))
    assert int(np.sum(a&b))<=24
    wrong=support(B[:2]+[B[2]-3600])
    out=dict(cohort=len(t),base=base,controls=table,intersection=int((a&b).sum()),
            between_clocks=int(((o>A[2]-3600)&(o<=B[2])).sum()),
            dec_early_added=int((wrong&~b).sum()),dec_admissible_lost=int((b&~wrong).sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
