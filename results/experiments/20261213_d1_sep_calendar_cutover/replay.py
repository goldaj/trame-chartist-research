from datetime import datetime, timezone, timedelta
from pathlib import Path
import hashlib, json, sys
import numpy as np
B=int(datetime(2020,1,1,tzinfo=timezone.utc).timestamp())
E=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
DAY=86400
def main(ref,reg):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as g:
        s=(g["t"]>=B)&(g["t"]<E);t,y,p,q=(g[k][s] for k in ("t","y","prior","additive"))
    assert np.array_equal(t,np.arange(B,E,DAY))
    o=t-DAY
    truth=(q>p)==(y==1)
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[truth].sum())
    docs=[r for r in json.loads(Path(reg).read_text())["quarterly"] if r.get("full")]
    assert len(docs)==3
    fix=lambda s:int(datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
    table=[fix(r["table1"]) for r in docs]
    full=[fix(r["full"]) for r in docs]
    assert [int((b-a)//DAY) for a,b in zip(table,full)]==[21,21,0]
    def mask(al):
        A=[]
        for a,b in zip(al,full):
            first=a//DAY*DAY+DAY
            z=(o>=first)&(o<first+7*DAY)
            A.append((z,int(z.sum()),int((z&(o<=b)).sum())))
        return {k:v for k,v in zip(("mask","docs_active","premature"),(np.logical_or.reduce([z for z,_,_ in A]),sum(n>0 for _,n,_ in A),sum(e for _,_,e in A)))}
    Gold=mask(full)["mask"]
    out=dict(n=len(o),baseline=base,controls={})
    for n,z in (("qualified",full),("summary_stamp",table),("constant_plus_21",[a+21*DAY for a in table])):
        r=mask(z);x=r.pop("mask");err=x&~truth
        out["controls"][n]=dict(**r,origins=int(x.sum()),intersection=int((x&Gold).sum()),errors=int(err.sum()),oracle=base+float(w[err].sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
