"""H1-856: nested fixed random Fourier features with capacity × duration."""
import json,sys,time
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, tripareto_h1_855 as p,mediancommon_h1_852 as m,linetransfer_h1_854 as le,linecert_d1_768 as kernel
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="021894dd7e79b97e77e3ec898a6ff93a78acc772"

def scaled(a,b):
    mu=a.mean(0);sd=np.maximum(a.std(0),.1)
    return np.clip((a-mu)/sd,-5,5),np.clip((b-mu)/sd,-5,5)

def map_features(a,b,seed):
    rng=np.random.default_rng(seed)
    P=rng.normal(size=(a.shape[1],64))/np.sqrt(a.shape[1])
    phi=rng.uniform(0,2*np.pi,size=64)
    def f(x):return np.cos(x@P+phi)*np.sqrt(2)
    a,b=f(a),f(b);u=a.mean(0)
    return a-u,b-u

def experiment(a,y,b,width):
    a=a[:,:width];b=b[:,:width];y=y-y.mean()
    G=a.T@a/len(a)+.1*np.eye(width);r=a.T@y/len(a)
    eta=.8/np.linalg.eigvalsh(G)[-1];w=np.zeros(width)
    out={}
    for i in range(1,129):
        w+=eta*(r-G@w)
        if i in (16,128):out[str(i)]=w.copy()
    if width==64:out["direct"]=np.linalg.solve(G,r)
    return {k: (b@w,a@w) for k,w in out.items()}

def check():
    x=np.arange(128,dtype=float)/10
    a,b=scaled(np.c_[x,np.sin(x)],np.c_[x[::-1],np.sin(x[::-1])])
    u,v=map_features(a,b,41)
    z=experiment(u,(x>=6).astype(float),v,64)
    assert np.linalg.norm(z["128"][0]-z["direct"][0])<np.linalg.norm(z["16"][0]-z["direct"][0])
    assert abs(z["128"][0].mean())<1.e-14
    p.check();m.check();le.check()

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,prior,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    pp,po=p.make(mt,mx,end);mm,mo=m.make(mt,mx,end)
    kernel.parse=le.aligned_parse
    z,zo=kernel.forms(mt,mx,end)
    x=np.c_[pp["full"],pp["coarse"],mm["full"],mm["clock"],z["full"]]
    use=oo&po&mo&zo
    embargo=stamp("2017-01-01")-20*tr.H1
    train=(ts<embargo)&use
    adj=use[ii];ca=ii[adj]
    assert train.sum()>30000 and adj.sum()>43000
    a,b=scaled(x[train],x[ca]);ys=yy[train].astype(float)
    ref={"base":q.copy()};tm={}
    then=time.process_time()
    entire=np.r_[a,b]; padded=np.r_[ys,np.zeros(len(b))]
    mask=np.arange(len(entire))<len(a)
    dr=fit(entire,padded,mask,np.arange(len(a),len(entire)))
    ref["ridge"]=q.copy();ref["ridge"][adj]=np.clip(q[adj]+.5*dr,0,1)
    tm["ridge"]=time.process_time()-then
    zz={};then=time.process_time()
    for seed in (41,73):
        u,v=map_features(a,b,seed)
        for width in (16,64):
            for k,delta in experiment(u,ys,v,width).items():
                name="cross" if width==64 and k=="128" else f"fourier_{width}_{k}"
                zz.setdefault(name,[]).append(delta)
    tm["fourier_batch"]=time.process_time()-then
    trainloss={}
    for k,data in zz.items():
        z,h=tuple(np.mean([d[i] for d in data],axis=0) for i in (0,1))
        trainloss[k]=float(np.mean((h-ys+ys.mean())**2))
        ref[k]=q.copy();ref[k][adj]=np.clip(q[adj]+.5*z,0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      grammar_sha256={v.__name__:sha256(Path(v.__file__).read_bytes()).hexdigest() for v in (p,m,le,kernel)},
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_train=int(train.sum()),fields=x.shape[1],
      coverage=int(adj.sum()),train_mse=trainloss,
      matched=summary(t[adj],y[adj],prior[adj],{k:v[adj] for k,v in ref.items()}),pooled=summary(t,y,prior,ref))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    (out/"cpu.json").write_text(json.dumps(tm,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=prior,adjustable=adj,**ref)
if __name__=="__main__":
    run(Path(sys.argv[1]))
