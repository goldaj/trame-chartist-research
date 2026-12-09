"""H1-858: first reversal that disappears only in ounces."""
import csv,json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.xausyncext_h1_844 import SUMS as OLD,SOURCE
from research.token_grammar.xauseparate_d1_764 import NEW
PROTOCOL="7797c5ff7dd0db6ce54273d79f8f4738ed07d93f"
SUMS=OLD|NEW

def glyph(a,b,mode):
    n,w=a.shape
    c=a-b
    x=np.sign(np.round(a,12));z=np.sign(np.round(c,12))
    out=np.zeros((n,5))
    for j in range(1,w):
        t=x[:,j-1];u=x[:,j];p=z[:,j-1];q=z[:,j]
        if mode=="inverse":hit=(p==t)&(t*u==1)&(p*q==-1)
        elif mode=="btc":hit=t*u==-1
        else:hit=(p==t)&(t*u==-1)&(p*q==1)
        hit&=out[:,0]==0
        out[hit]=np.c_[np.ones(n),np.full(n,(j+1)/4),t,np.tanh(100*a[:,j]),np.tanh(100*c[:,j])][hit]
    return out

def check():
    a=np.array([[.002,-.001,.004]])
    b=np.array([[0.,-.003,.001]])
    f=glyph(a,b,"full")
    assert f[0,1]==.5 and f[0,2]==1
    assert not glyph(a,b*0,"full").any()
    assert not glyph(a[:,:1],b[:,:1],"full").any()
    np.testing.assert_array_equal(f,glyph(a[:,:2],b[:,:2],"full"))
    np.testing.assert_allclose(np.diff(np.log(np.array([10.,14.,11.])*5)),
                               np.diff(np.log(np.array([10.,14.,11.]))),atol=1e-14)

def load_gold(folder):
    t=[];p=[];ac=[]
    for month,h in sorted(SUMS.items()):
        f=folder/f"{month}.csv"
        assert sha256(f.read_bytes()).hexdigest()==h
        with f.open(newline="") as s:
            r=csv.reader(s)
            assert next(r)==["timestamp","open","high","low","close"]
            for row in r:
                a=int(row[0]);o,hi,lo,c=map(float,row[1:])
                assert a%60000==0 and 0<lo<=min(o,c)<=max(o,c)<=hi
                end=a//1000+60
                assert not t or t[-1]<end
                t.append(end);p.append(c);ac.append(hi>lo)
    return np.array(t),np.log(p),np.array(ac)

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60);gt,gx,moved=load_gold(root/"exotic830")
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    want=end[:,None]-900*np.arange(5,-1,-1)
    mn=want[:,:,None]-60*np.arange(4,-1,-1)
    j=np.minimum(np.searchsorted(gt,mn),len(gt)-1)
    k=np.minimum(np.searchsorted(mt,want[:,1:]),len(mt)-1)
    full_ok=(gt[j]==mn).all((1,2))&moved[j].any(2).all(1)&(mt[k]==want[:,1:]).all(1)
    a=np.diff(np.log(mx[k,3]),axis=1)
    b=np.diff(gx[j[:,:,-1]],axis=1)
    mat=dict(full=glyph(a,b[:,1:],"full"),inverse=glyph(a,b[:,1:],"inverse"),
             lagged=glyph(a,b[:,:-1],"full"),btc=glyph(a,np.zeros_like(a),"btc"))
    ok=oo&full_ok
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()};counts={}
    for name,qx in mat.items():
        flag=qx[:,0]>0
        counts[name]={k:int((m&flag).sum()) for k,m in (("train_long",rich),("train_short",short))}
        counts[name]["monitor"]=int((adj&flag[ii]).sum())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,gold_pins=SUMS,source=SOURCE,h1_sha256=tr.SOURCE,reference_sha256=base,
      n_short=int(short.sum()),n_long=int(rich.sum()),coverage=int(adj.sum()),counts=counts)
    out.mkdir(parents=True,exist_ok=True)
    if counts["full"]["train_long"]<40 or adj.sum()<1000:
        result["fit"]=False
        (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
        return
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result.update(fit=True,matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
