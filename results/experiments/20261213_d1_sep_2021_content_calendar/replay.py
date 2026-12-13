from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,sys
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
D=86400
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
def main(path,panel):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==ref
    with np.load(path,allow_pickle=False) as g:
        s=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,p,q=(g[k][s] for k in ("t","y","prior","additive"))
    assert np.array_equal(t,np.arange(B(2021),B(2022),D))
    o=t-D;truth=(q>p)==(y==1)
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    b=float(w[truth].sum())
    assert hashlib.sha256(Path(panel).read_bytes().rstrip()+b"\n").hexdigest()=="84affcc848e97c21080ed1dcde098f7e7f10f7cd4c8849e1b3d49c7b4f43aa54"
    A=json.loads(Path(panel).read_text())
    assert len(A)==4 and all(r["announcement"].startswith("2021-") for r in A)
    masks=[]
    for r in A:
        ts=int(datetime.fromisoformat(r["announcement"].replace("Z","+00:00")).timestamp())
        u=(ts//D+1)*D
        z=(o>=u)&(o<u+7*D)
        assert z.sum()==7 and int(o[z].min())>ts
        masks.append(z)
    def score(ids):
        mask=np.any(np.array(masks)[ids],axis=0)
        e=mask&~truth
        return dict(origins=int(mask.sum()),errors=int(e.sum()),oracle=b+float(w[e].sum()))
    meds=["pce_median_for_2021_pct","pce_median_for_2022_pct"]
    med=[[j for j in range(1,4) if A[j][g]!=A[j-1][g]] for g in meds]
    risk=[j for j in range(1,4) if A[j]["risk_count"]!=A[j-1]["risk_count"]]
    unc=[j for j in range(1,4) if A[j]["uncertainty_count"]!=A[j-1]["uncertainty_count"]]
    assert med==[[1,2,3],[1,2,3]] and risk==[1,3] and unc==[1]
    result=dict(n=len(t),baseline=b,full_calendar=score([0,1,2,3]),revision_calendar=score([1,2,3]),near_median=score(med[0]),far_median=score(med[1]),risk=score(risk),uncertainty=score(unc),september_median_only=score([2]),risk_within_median_origins=14,uncertainty_within_median_origins=7)
    print(json.dumps(result,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
