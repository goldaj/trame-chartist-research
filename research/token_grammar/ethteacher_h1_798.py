"""H1-798: use native ETH/USDT supervised labels to decode BTC grammar."""
import csv,io,json,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.signedloop_h1_791 import axes,check as check_axes
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import time_month,next_month
PROTOCOL="2f27f3583fed21e7ee8f4af3f4bac2e5dcf53362"
MONTHS=[f"2020-{i:02}" for i in range(1,13)]
def load(folder):
    tape={};pins={};rejected=0;size=0
    for m in MONTHS:
        n=f"ETHUSDT-1h-{m}.zip";f=(folder/n).read_bytes();c=(folder/(n+".CHECKSUM")).read_bytes()
        pin,fn=c.decode("ascii").strip().split();assert fn.lstrip("*")==n and sha256(f).hexdigest()==pin
        size+=len(f)+len(c);lo=time_month(m);hi=time_month(next_month(m));pins[m]=pin
        with zipfile.ZipFile(io.BytesIO(f)) as z:
            csvname=n.removesuffix(".zip")+".csv"
            assert z.namelist()==[csvname] and z.getinfo(csvname).file_size<1_000_000
            with z.open(csvname) as stream:
                for r in csv.reader(io.TextIOWrapper(stream,encoding="ascii")):
                    s,e=int(r[0]),int(r[6]);t=s//1000+tr.H1
                    o,h,l,c,v=map(float,r[1:6])
                    if not (s%(tr.H1*1000)==0 and lo<=s//1000<hi and e==t*1000-1 and v>0
                            and np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h):
                        rejected+=1;continue
                    assert t not in tape
                    tape[t]=(o,h,l,c,v)
    assert size<700_000
    return tape,pins,rejected,size
def desc(a):
    s=axes(a);r=np.round(a[:,:,1]-a[:,:,2],12).reshape(-1,4,4).sum(2)
    u=np.divide(r,r.sum(1,keepdims=True),out=np.zeros_like(r),where=r.sum(1,keepdims=True)>1e-14)
    return np.c_[s.mean(2).reshape(-1,8),abs(s).mean(2).reshape(-1,8),u]
def model(z,lab,x):
    mu=z.mean(0);sd=np.maximum(1.,z.std(0));u=(z-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(lab-lab.mean())/len(u))
    return ((x-mu)/sd)@f
def check():
    check_axes()
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[80]]
    a,ok=source(t,x,o);x[81:,:4]*=10
    b,g=source(t,x*9,o)
    assert ok.all() and g.all()
    np.testing.assert_allclose(desc(a),desc(b),atol=1e-12)
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-3*tr.H1
    tape,pins,rejected,size=load(Path("exotic798/source"));tt=np.array(sorted(tape));xx=np.array([tape[i] for i in tt])
    a,aa=source(ht,hx,end);b,bb=source(tt,xx,end)
    s=np.minimum(np.searchsorted(tt,t),len(tt)-1);j=np.minimum(np.searchsorted(tt,t-tr.H1),len(tt)-1)
    complete=(tt[s]==t)&(tt[j]==t-tr.H1)
    ly=xx[s,3]>xx[j,3]
    ok=aa&bb&complete
    x=desc(a);z=desc(b)
    pred={k:q.copy() for k in ("base","cross","self","blend","shift")}
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==h)
        if train.sum()<720 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        e=model(z[train],ly[train],x[ev])
        s=model(x[train],y[train],x[ev])
        sh=model(z[train],np.roll(ly[train],83),x[ev])
        for k,r in dict(cross=e,self=s,blend=.5*(e+s),shift=sh).items():pred[k][ev]=np.clip(q[ev]+.5*r,0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      eth_archive_pins=pins,eth_rejected_rows=rejected,download_bytes=size,unique_eth_hours=len(tape),
      native_label_agreement=float((ly[adj]==y[adj]).mean()),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
