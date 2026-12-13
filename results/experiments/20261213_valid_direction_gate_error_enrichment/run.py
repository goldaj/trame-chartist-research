from pathlib import Path
import hashlib,json,sys,numpy as np
def run(h, path):
    f=Path(path); prefix="cut" if h=="H1" else "additive"; dt=3600 if h=="H1" else 86400
    sha={"H1":"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",
         "D1":"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"}[h]
    assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y",prefix,"prior")]
    assert len(t)=={"H1":43800,"D1":1826}[h] and (t%dt==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
    keep=(t[1:-1]==t[2:]-dt)&(t[:-2]==t[2:]-2*dt)
    b=q>p;y=y.astype(bool); orig=t[2:][keep]-dt
    truth=y[2:][keep];base=b[2:][keep];prev=y[1:-1][keep];used=(b[1:-1]!=y[1:-1])[keep]
    assert len(truth)=={"H1":43796,"D1":1824}[h]
    opportunity=prev!=base; used=used&opportunity
    good=truth!=base
    assert np.array_equal(good[opportunity],(truth==prev)[opportunity])
    margin=abs(q-p)[2:][keep]
    quarter=(orig.astype("datetime64[s]").astype("datetime64[M]").astype(int)//3)
    band=np.searchsorted([.01,.03],margin,side="left")
    group=quarter*6+base.astype(int)*3+band
    prob=np.zeros(len(truth));groups=nontrivial=exchangeable=0
    for g in np.unique(group[opportunity]):
        m=opportunity&(group==g); n=int(m.sum());k=int((used&m).sum());groups+=1
        if 0<k<n: nontrivial+=1;exchangeable+=k
        prob[m]=k/n
    w=np.where(truth,.5/truth.sum(),.5/(~truth).sum())*100
    def counts(mask):
        return dict(repairs=[float(mask@(good&(truth==k))) for k in (0,1)],
                    harms=[float(mask@(~good&(truth==k))) for k in (0,1)],
                    delta=float(w@np.where(good,mask,-mask)),
                    repairs_weighted=float(w@(mask*good)))
    base_score=float(w@~good); a=counts(used.astype(float));e=counts(prob)
    assert abs(base_score+a["delta"]-{"H1":49.43706362055168,"D1":49.04683651296339}[h])<1e-8
    out=dict(h=h,n=len(truth),opportunities=int(opportunity.sum()),selected=int(used.sum()),
        possible_errors=int((opportunity&good).sum()),groups=groups,nontrivial_groups=nontrivial,
        exchangeable_selected=exchangeable,base=base_score,observed=a,expected=e,
        observed_minus_null=a["delta"]-e["delta"],oracle_selected=base_score+a["repairs_weighted"])
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
