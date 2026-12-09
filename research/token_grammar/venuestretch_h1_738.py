"""H1-738: cross-venue rank salience and close geometry."""
from hashlib import sha256
import csv,json,zipfile
from io import TextIOWrapper
from research.s3r_exotic.binance_full import MONTHS,load_month,name
from research.s3r_exotic.binance_flows import window
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="4e8aace09709f6142cbf3c0d71fc06e74ac45081"
def tape(folder):
    pins={};out={};invalid=0
    for m in MONTHS:
        info,valid=load_month(folder,m,False);pins[m]=info["sha256"]
        base=name(m)
        with zipfile.ZipFile(folder/base) as z, z.open(base.removesuffix(".zip")+".csv") as stream:
            for row in csv.reader(TextIOWrapper(stream,encoding="ascii")):
                k=int(row[0])//1000+tr.H1;o,h,l,c=map(float,row[1:5])
                if k not in valid or int(row[6])!=k*1000-1 or int(row[0])%(tr.H1*1000)!=0:
                    continue
                if not(np.isfinite([o,h,l,c]).all() and 0<l<=min(o,c)<=max(o,c)<=h):
                    invalid+=1;continue
                assert k not in out
                out[k]=(o,h,l,c)
    return out,pins,invalid
def geometry(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    w=np.round(hi-lo,12)
    z=np.round(2*cl-hi-lo,12)
    p=np.clip(np.divide(z,w,out=np.zeros_like(w),where=w>0),-1,1)
    r=(w[:,:,None]>w[:,None,:]).mean(2)
    return r,p
def block(x):
    return x.reshape(-1,4,4).mean(2)
def interact(r,p):
    return [block(r*p),block(np.roll(r,3,axis=1)*p),block(abs(r)*p)]
def fields(x,z):
    a,p=geometry(x);b,s=geometry(z);d=a-b
    m=np.c_[block(p),block(s),block(d)]
    x,y,z=interact(d,(p+s)/2)
    return dict(cross=np.c_[m,x],rotated=np.c_[m,y],absolute=np.c_[m,z],margins=m)
def check():
    t=np.arange(1,21)*tr.H1;a={k:(10.,14.,8.,12.) for k in t}
    z,ok=window(np.array([t[16],t[17]]),a,16)
    assert ok.all();a.pop(t[17])
    zz,ok=window(np.array([t[16],t[17]]),a,16)
    np.testing.assert_equal(ok,[True,False]);np.testing.assert_equal(z[0],zz[0])
    x=np.log(z[:,::-1])
    a,b=fields(x,x),fields(x,x+np.log(17.))
    for k in a:np.testing.assert_equal(a[k],b[k])
    r=np.zeros((1,16));r[0,[3,10]]=[.5,-.5]
    p=np.zeros_like(r);p[0,[3,10]]=1
    a,b,c=interact(r,p)
    assert np.any(a!=b) and np.any(a!=c)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,st=source(ht,hx,end);tp,pins,invalid=tape(Path("crossvenue02"));v,bn=window(end,tp,16)
    ok=st&bn
    fs=fields(x,np.log(np.where(bn[:,None,None],v[:,::-1,:],1.)))
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,binance_pins=pins,binance_invalid_rows=invalid,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,12:]!=fs["cross"][adj,12:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

