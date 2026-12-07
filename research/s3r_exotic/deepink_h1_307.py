"""H1-307: matched neural width and training duration on the same features."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record
from research.s3r_exotic.parallax_h1_207 import encode
PROTOCOL="942b6c8cd264e6bc5a1d611894dc97f0eb3932be"
SEEDS=(307,308)
WIDTH=(8,64)
STEPS=(20,80)

def normalize(r):
    n=np.linalg.norm(r,axis=1,keepdims=True)
    return np.divide(r,n,out=np.zeros_like(r),where=n>0)

def model(x,z,y,width,seed,batch):
    rng=np.random.default_rng(seed)
    w=rng.normal(0,1/np.sqrt(x.shape[1]),size=(x.shape[1],width))
    v=rng.normal(0,.1/np.sqrt(width),size=width)
    b=np.zeros(width)
    c=0.
    out={}
    for step,j in enumerate(batch,1):
        a=x[j]
        h=np.tanh(a@w+b)
        e=(h@v+c-y[j])/len(j)
        d=e[:,None]*v[None,:]*(1-h*h)
        w-=.04*(a.T@d)
        v-=.04*(h.T@e)
        b-=.04*d.sum(0)
        c-=.04*e.sum()
        if step in STEPS: out[step]=(np.tanh(z@w+b)@v+c)
    return out

def batch_for(n,seed):
    return np.random.default_rng(seed+10000).integers(n,size=(STEPS[-1],128))

def check():
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    o=t[70:71]
    q,ok=encode(o,t,p)
    assert ok.all() and q.shape==(1,16) and not normalize(q*0).any()
    p[71:]*=30
    r,s=encode(o,t,p*17)
    assert s.all()
    np.testing.assert_array_equal(q,r)
    keep=t!=t[54]
    assert not encode(o,t[keep],p[keep])[1].any()
    x=np.arange(40).reshape(10,4)*.1
    y=np.arange(10)*.02
    b=batch_for(8,SEEDS[0])
    for width in WIDTH:
        early=model(x[:8],x[8:],y[:8],width,SEEDS[0],b[:20])
        both=model(x[:8],x[8:],y[:8],width,SEEDS[0],b)
        np.testing.assert_array_equal(early[20],both[20])
        assert not np.array_equal(both[20],both[80])

def run(root,folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    a,ref=record(root,54)
    t,y,prior,q=(a[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<END
    r,ok=encode(t-H1,ts+H1,p)
    x=np.c_[normalize(r),q-prior]
    nets={f"w{w}_t{s}":(w,s) for w in WIDTH for s in STEPS}
    outputs={k:q.copy() for k in ("cut","linear",*nets)}
    year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    folds={}
    for yr in range(2017,2022):
        a=int(np.datetime64(str(yr),"s").astype(int))
        tr=ok&(t<a-20*H1)
        ev=ok&(year==yr)
        n=int(tr.sum())
        folds[str(yr)]=dict(train_n=n,test_n=int(ev.sum()) if n>=720 else 0)
        if n<720: continue
        mu=x[tr].mean(0);sd=np.maximum(1.,x[tr].std(0))
        v,z=(x[tr]-mu)/sd,(x[ev]-mu)/sd
        yres=y[tr]-q[tr]
        f=np.linalg.solve(v.T@v/n+.1*np.eye(v.shape[1]),v.T@yres/n)
        outputs["linear"][ev]=np.clip(q[ev]+.5*(z@f),0,1)
        bags={}
        for seed in SEEDS:
            b=batch_for(n,seed)
            bags[str(seed)]=sha256(b.tobytes()).hexdigest()
            for w in WIDTH:
                for s,val in model(v,z,yres,w,seed,b).items():
                    key=f"w{w}_t{s}"
                    if seed==SEEDS[0]: outputs[key][ev]=np.clip(q[ev]+.5*val,0,1)/len(SEEDS)
                    else: outputs[key][ev]+=np.clip(q[ev]+.5*val,0,1)/len(SEEDS)
        folds[str(yr)]["batch_hashes"]=bags
    months,inv=np.unique(month(t),return_inverse=True)
    d=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    boot={};pooled={};annual={}
    for k,v in outputs.items():
        co=confusion(y,v,prior)
        blocks=np.array([co[inv==i].sum(0) for i in range(len(months))])
        boot[k]=ba(blocks[d].sum(1))
        pooled[k]=dict(ba=float(ba(co.sum(0))),brier=float(np.mean((v-y)**2)),
                      changes=int(np.count_nonzero((v>prior)!=(q>prior))))
        annual[k]=[float(ba(co[year==i].sum(0))) for i in range(2017,2022)]
    compar=[(k,j) for k in nets for j in ("cut","linear")]+[
        ("w8_t80","w8_t20"),("w64_t80","w64_t20"),("w64_t20","w8_t20"),("w64_t80","w8_t80")]
    intervals={}
    for a,b in compar:
        diff=boot[a]-boot[b]
        intervals[f"{a}-{b}"]=dict(delta=pooled[a]["ba"]-pooled[b]["ba"],
            ci95=np.quantile(diff,[.025,.975]).tolist(),lower_corrected=float(np.quantile(diff,.05/len(compar))))
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_sha256=ref,
           seeds=SEEDS,budgets={k:dict(parameters=w*19+1,steps=s) for k,(w,s) in nets.items()},
           pooled=pooled,annual=annual,folds=folds,paired_month=intervals,
           implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=prior,**outputs)
    print(json.dumps({"pooled":pooled,"paired_month":intervals},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.data,a.out)
