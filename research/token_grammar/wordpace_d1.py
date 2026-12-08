"""Compare feedback-selected word lengths against fixed and stale cut clocks."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="d58cb54e6d1780a2025836734d3e3357dcdd9eac"
SEED=20261208

def cuts(a):
    end=0;out=[];sg=[]
    while end<len(a):
        longer=len(sg)>=2 and sg[-1]==sg[-2] and sg[-1]!=0
        nxt=end+(4 if longer else 2)
        if nxt>len(a):break
        sg.append(np.sign(np.round(sum(a[end:nxt]),12)))
        out.append(nxt);end=nxt
    return out

def pack(r,mode,earlier):
    x=[];zz=[]
    def eff(v):return sum(v)/max(sum(abs(v)),1e-14)
    for i,a in enumerate(r):
        c=list(range(2,len(a)+1,2)) if mode=="fixed" else cuts(a if mode=="current" else earlier[i])
        z=np.split(a,c);e=[eff(v) for v in z[:-1]]
        big=sum(len(v)==4 for v in z[:-1])
        x.append([len(e)/8,big/max(1,len(e)),np.mean(e) if e else 0,e[-1] if e else 0,
                  eff(z[-1]),len(z[-1])/4])
        zz.append([len(e),big,len(z[-1])])
    return np.array(x),np.array(zz)

def check():
    check_source()
    a=np.ones(16)
    assert cuts(a)==[2,4,8,12,16]
    assert cuts(a[:7])==[2,4]
    assert cuts([1,1,-1,-1,-1,-1,1,1])==[2,4,6]
    np.testing.assert_equal(pack(a[None,:7],"current",None)[1],[[2,0,3]])

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    r2,_,valid2=source(ht,hx,t-2*tr.DAY);ok&=valid2
    c,zc=pack(r,"current",r2);f,zf=pack(r,"fixed",r2);w,zw=pack(r,"stale",r2)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],fixed=np.c_[m,f],stale=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      words={k:dict(closed=int(s[adj,0].sum()),four_hours=int(s[adj,1].sum()),
                    mean_open=float(s[adj,2].mean())) for k,s in (("current",zc),("stale",zw),("fixed",zf))},
      window_closed_count_diff_vs_stale_pct=float(100*(zc[adj,0]!=zw[adj,0]).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
