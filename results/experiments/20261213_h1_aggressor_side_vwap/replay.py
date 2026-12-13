from pathlib import Path
from hashlib import sha256
import csv, io, json, zipfile
import numpy as np
from research.token_grammar.wickchoir import read,summary
from research.token_grammar import triscope as tr

H=3600
stamp=lambda s:int(np.datetime64(s,"s").astype(int))
def source():
    data=[]; pins={}; discarded=0
    for year in (2020,2021):
        for month in range(1,13):
            key=f"{year}-{month:02d}"
            p=Path("crossvenue02")/f"BTCUSDT-1h-{key}.zip"
            raw=p.read_bytes()
            h,n=Path(str(p)+".CHECKSUM").read_text().split()
            assert n.lstrip("*")==p.name and sha256(raw).hexdigest()==h
            pins[key]=h
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                assert z.namelist()==[p.stem+".csv"]
                for r in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
                    if not r[0].isdigit():continue
                    a=int(r[0]); end=int(r[6]);
                    if a%(H*1000)!=0 or end!=a+H*1000-1:
                        discarded+=1; continue
                    assert stamp(key+"-01")<=a//1000<stamp("2022-01-01")
                    data.append([a//1000+H,*[float(r[i]) for i in (1,2,3,4,5,7,9,10)]])
    a=np.array(data);assert (np.diff(a[:,0])>0).all()
    return a,pins,discarded

def vwap(x):
    op,hi,lo,cl,v,q,vb,qb=x.T
    assert (op>0).all() and (hi>=np.maximum(op,cl)).all() and (lo<=np.minimum(op,cl)).all()
    ok=(vb>0)&(v>vb)&(qb>0)&(q>qb)
    wp=np.divide(qb,vb,out=np.ones_like(v),where=ok)
    wn=np.divide(q-qb,v-vb,out=np.ones_like(v),where=ok)
    wa=np.divide(q,v,out=np.ones_like(v),where=ok)
    assert np.all((np.c_[wp[ok],wn[ok]]>=lo[ok,None]-1e-5)&(np.c_[wp[ok],wn[ok]]<=hi[ok,None]+1e-5))
    np.testing.assert_allclose((wp[ok]*vb[ok]+wn[ok]*(v[ok]-vb[ok]))/v[ok],wa[ok],rtol=1e-12)
    return np.c_[np.log(cl/op),np.log(hi/lo),np.log(wa/cl),2*vb/np.maximum(v,1e-12)-1],1e4*np.log(wp/wn),ok
def run():
    x=np.array([[100,102,98,101,20,2000,10,1010]],float)
    _,s,_=vwap(x); x[:,:4]*=10;x[:,[5,7]]*=10
    np.testing.assert_allclose(s,vwap(x)[1],rtol=1e-14)
    a,pins,discarded=source(); close=a[:,0].astype(np.int64)
    x,signal,valid=vwap(a[:,1:])
    ref=Path("exotic54/private_predictions.npz")
    assert sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as z:t,y,p,base=(z[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<stamp("2022-01-01")
    ht,hx=read("H1",Path("input"),H)
    assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    j=np.searchsorted(ht,t)
    assert np.array_equal(ht[j],t) and np.array_equal(ht[j-1],t-H) and np.array_equal(y,hx[j,3]>hx[j-1,3])
    origin=t-H; want=origin[:,None]-np.array([2,1])[None,:]*H
    k=np.minimum(np.searchsorted(close,want),len(close)-1)
    good=(close[k]==want).all(1)&valid[k].all(1)
    train=good&(t<stamp("2021-01-01")-20*H)
    ev=good&(origin>=stamp("2021-01-01"))
    assert sum(train)>8000 and sum(ev)>8000
    z=x[k[:,-1]]
    obs={"core":z,"cross":np.c_[z,signal[k[:,-1]]],"delay":np.c_[z,signal[k[:,0]]],"volume":np.c_[z,np.log1p(a[k[:,-1],5])]}
    preds={"base":base[ev].copy()};rep={}
    for name,u in obs.items():
        w=u[train]; mu=w.mean(0);sig=np.maximum(w.std(0),.001)
        w=np.clip((w-mu)/sig,-6,6)
        coef=np.linalg.solve(w.T@w/len(w)+.1*np.eye(w.shape[1]),w.T@(y[train]-base[train])/len(w))
        b=np.clip(base[ev]+.5*np.clip((u[ev]-mu)/sig,-6,6)@coef,0,1)
        preds[name]=b
        q=b>p[ev];r=base[ev]>p[ev];yy=y[ev]
        rep[name]=[int(sum((q==yy)&(r!=yy))),int(sum((q!=yy)&(r==yy)))]
    print(json.dumps(dict(metrics=summary(t[ev]-H,y[ev],p[ev],preds),n_train=int(sum(train)),n_test=int(sum(ev)),repairs_harms=rep,
        price_sign_agreement=float(np.mean(np.sign(signal[k[ev,-1]])==np.sign(z[ev,0]))),pins=pins,discarded=discarded),sort_keys=True))
if __name__=="__main__":run()
