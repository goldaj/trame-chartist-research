"""D1-714: train ETH, test BTC on same venue and same quote."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethteacher_h1_798 import desc,model
from research.token_grammar.eurhour_h1_796 import epoch
from research.token_grammar.wickchoir import read,summary,bars
PROTOCOL="a0434ef5807b1cea6860cf254bc88362ea60fb32"
PINS={
 2018:"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4",
 2019:"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2",
 2020:"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014",
 2021:"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"}
def native(folder):
    data={};size=0;bad=0;counts={}
    for year,sha in PINS.items():
        raw=(folder/f"ethusd-{year}.json").read_bytes()
        assert sha256(raw).hexdigest()==sha and len(raw)<73000
        size+=len(raw);lo=epoch(f"{year}-01-01");hi=epoch(f"{year+1}-01-01")
        d=json.loads(raw)["data"];assert d["pair"]=="ETH/USD"
        seen=set();count=0
        for r in d["ohlc"]:
            t=int(r["timestamp"])
            o,h,l,c,v=[float(r[k]) for k in ("open","high","low","close","volume")]
            if not (lo<=t<hi and t%tr.DAY==0 and np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>0):
                bad+=1;continue
            assert t not in seen and t+tr.DAY not in data
            seen.add(t);count+=1;data[t+tr.DAY]=(o,h,l,c,v)
        counts[year]=count
    assert size<300000
    return data,counts,bad,size
def pack(t,x,end):
    g=end[:,None]-np.arange(15,-1,-1)*tr.DAY
    k=np.minimum(np.searchsorted(t,g),len(t)-1)
    return desc(np.log(x[k,:4])),(t[k]==g).all(1)
def check():
    t=np.arange(80)*tr.DAY;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[70]]
    z,a=pack(t,x,o);x[71:,:4]*=10
    y,b=pack(t,x*9,o)
    assert a.all() and b.all();np.testing.assert_allclose(z,y,atol=1e-12)
def points(t,x,where):
    j=np.minimum(np.searchsorted(t,where),len(t)-1)
    return x[j,3],t[j]==where
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);day,v=bars(ht,hx,tr.DAY,tr.H1)
    tape,counts,bad,size=native(Path("daily714/source"))
    te=np.array(sorted(tape));ve=np.array([tape[i] for i in te])
    x,a=pack(day,v,t-2*tr.DAY);z,b=pack(te,ve,t-2*tr.DAY)
    c,e=points(te,ve,t);d,f=points(te,ve,t-tr.DAY)
    ly=c>d
    bu,oa=points(day,v,t);bv,ob=points(day,v,t-tr.DAY)
    ok=a&b&e&f&oa&ob
    assert np.all(((bu>bv)==y)[ok])
    start=epoch("2020-01-01");stop=epoch("2022-01-01")
    train=ok&(t>=epoch("2018-01-01"))&(t<start-20*tr.DAY)
    ev=ok&(t>=start)&(t<stop)
    assert train.sum()>=90 and ev.any() and t[train].max()+20*tr.DAY<t[ev].min()
    h=model(z[train],ly[train],x[ev]);s=model(x[train],y[train],x[ev])
    sh=model(z[train],np.roll(ly[train],31),x[ev])
    pred={k:q.copy() for k in ("base","cross","self","blend","shift")}
    for k,r in dict(cross=h,self=s,blend=.5*(h+s),shift=sh).items():pred[k][ev]=np.clip(q[ev]+.5*r,0,1)
    assert all(np.array_equal(w[~ev],q[~ev]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,train=int(train.sum()),adjustable=int(ev.sum()),
      eth_archive_pins=PINS,eth_counts=counts,eth_rejected_rows=bad,download_bytes=size,
      eth_btc_label_agreement=float((ly[ev]==y[ev]).mean()),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=ev,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
