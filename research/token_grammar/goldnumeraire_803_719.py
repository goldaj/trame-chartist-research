"""H1-803 / D1-719: compare causal BTC/PAXG numeraire with BTC/USDT."""
import csv,io,json,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.venueglyph_h1 import tape as btc_tape
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.ethphase_source import time_month,next_month
PROTOCOL={"H1":"938ba3a332a1b9ed65fe8c073682d51b3527b95a","D1":"f0f4a62348705bb6e5548f066447d9d521797caa"}
MONTHS=[f"2020-{i:02}" for i in range(9,13)]+[f"2021-{i:02}" for i in range(1,13)]
def load(folder):
    prices={};pins={};rejected=0;zero=0;size=0;seen=set()
    for m in MONTHS:
        n=f"PAXGUSDT-1h-{m}.zip";f=(folder/n).read_bytes();c=(folder/(n+".CHECKSUM")).read_bytes()
        pin,fn=c.decode("ascii").strip().split();assert fn.lstrip("*")==n and sha256(f).hexdigest()==pin
        size+=len(f)+len(c);lo=time_month(m);hi=time_month(next_month(m));pins[m]=pin
        with zipfile.ZipFile(io.BytesIO(f)) as z:
            csvname=n.removesuffix(".zip")+".csv"
            assert z.namelist()==[csvname] and z.getinfo(csvname).file_size<1_000_000
            with z.open(csvname) as stream:
                for r in csv.reader(io.TextIOWrapper(stream,encoding="ascii")):
                    s,e=int(r[0]),int(r[6]);t=s//1000+tr.H1
                    o,h,l,c,v=map(float,r[1:6])
                    if not (s%(tr.H1*1000)==0 and lo<=s//1000<hi and e==t*1000-1 and v>=0
                            and np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h):
                        rejected+=1;continue
                    assert t not in seen;seen.add(t)
                    if v==0:zero+=1;continue
                    prices[t]=c
    assert size<900_000
    return prices,pins,rejected,zero,size
def on_grid(g,tt,x,age):
    j=np.maximum(np.searchsorted(tt,g,side="right")-1,0)
    k=g-tt[j]
    return np.log(x[j]),(k>=0)&(k<=age),k
def desc(x):
    fs=[]
    for n in (2,4,8,16):
        z=x[:,-n-1:]
        rank=(np.sign(np.round(z[:,-1,None]-z[:,:-1],12))).mean(1)
        den=abs(np.diff(z,axis=1)).sum(1)
        eff=np.divide(z[:,-1]-z[:,0],den,out=np.zeros(len(z)),where=den>1e-14)
        fs.extend((rank,eff))
    return np.array(fs).T
def check():
    t=np.arange(20)*tr.H1;y=np.arange(20)+100.;g=np.array([5*tr.H1,18*tr.H1+1])
    a,ok,k=on_grid(g,t,y,tr.H1);assert ok.all() and k.tolist()==[0,1]
    y[-1]*=35;v,_ok,_=on_grid(g,t,y,tr.H1);np.testing.assert_equal(a,v)
    assert not on_grid(g,np.delete(t,18),np.delete(y,18),tr.H1)[1][-1]
    z=np.log(np.arange(20)[None,:]+10)
    np.testing.assert_allclose(desc(z+.03),desc(z),atol=1e-12)
def build(root):
    check();p,pins,invalid,zero,size=load(root/"gold803/source")
    b,bpins,btc_invalid=btc_tape(root/"crossvenue02")
    bt=np.array(sorted(b));bp=np.array([b[t][3] for t in bt])
    gt=np.array(sorted(p));gp=np.array([p[t] for t in gt])
    assert len(gt)>1000 and gt.max()<=tr.END
    return bt,bp,gt,gp,dict(paxg_pins=pins,btc_pins=bpins,paxg_invalid=invalid,paxg_zero_volume=zero,
       btc_invalid=btc_invalid,paxg_source_bytes=size,paxg_positive_volume_hours=len(gt))
def run(root,mode,out,d):
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    bt,bp,gt,gp,src=d
    if mode=="H1":
        dt,ref=tr.hourly(root,54);h=tr.H1;lag=3*h;required=720;assert len(dt["t"])==43800;k="cut"
    else:
        dt,ref=tr.daily_record(root,38);h=tr.DAY;lag=2*h;required=90;assert len(dt["t"])==1826;k="additive"
    t,y,p,q=(dt[n] for n in ("t","y","prior",k))
    assert t.max()<tr.END
    grid=t[:,None]-lag-np.arange(16,-1,-1)*h
    b,a,_=on_grid(grid,bt,bp,0);g,ok,age=on_grid(grid,gt,gp,6*tr.H1)
    old,ko,_=on_grid(grid-7*tr.DAY,gt,gp,6*tr.H1)
    covered=(a&ok&ko).all(1);true=b-g
    fs=dict(cross=desc(true),usd=desc(b),gold=desc(g),both=np.c_[desc(b),desc(g)],lagged=desc(b-old))
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=covered&(t<start-20*h);ev=covered&(mo==m)
        if train.sum()<required or not ev.any():continue
        assert t[train].max()<grid[ev,-1].min()
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    sgn=np.sign(np.round(true[:,-1]-true[:,-2],12))!=np.sign(np.round(b[:,-1]-b[:,-2],12))
    r=dict(mode=mode,protocol=PROTOCOL[mode],implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(covered.sum()),adjustable=int(adj.sum()),
      ratio_sign_disagreement_on_covered=int(np.sum(covered&sgn)),
      recent_gold_age_hours_quantiles=np.quantile(age[covered,-1]/tr.H1,[0,.5,.95,1]).tolist() if covered.any() else [],
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}) if adj.any() else None,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    root=Path(".")
    mode=sys.argv[1]
    run(root,mode,Path(sys.argv[2]),build(root))
