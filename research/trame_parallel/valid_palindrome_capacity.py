"""VALID: controlled width x update-count grid on a fixed grammar."""
from pathlib import Path
from hashlib import sha256
import json,sys,numpy as np
from research.token_grammar import palindrome_clause_order_h1_1147 as h
from research.token_grammar import palindrome_clause_order_d1_1047 as d

SEEDS=(191,427)
WIDTHS=(8,32)
STEPS=(12,48)
RATE=.08
REG=.012

def train(u,v,y,width,seed):
    rng=np.random.default_rng(seed)
    W=rng.normal(0,1/np.sqrt(u.shape[1]),size=(max(WIDTHS),u.shape[1]))[:width].T.copy()
    B=np.zeros(width);a=np.zeros(width)
    r=y-y.mean();out={}
    for step in range(1,max(STEPS)+1):
        H=np.tanh(u@W+B); G=H-H.mean(axis=0)
        e=G@a-r
        dh=e[:,None]*a*(1-H*H)
        dW=u.T@dh/len(u)+REG*W;dB=dh.mean(0)
        da=G.T@e/len(u)+REG*a
        W-=RATE*dW;B-=RATE*dB;a-=RATE*da
        if step in STEPS:
            train_H=np.tanh(u@W+B);mu=train_H.mean(0)
            pred=(np.tanh(v@W+B)-mu)@a
            loss=np.mean(((train_H-mu)@a-r)**2)
            assert np.isfinite(pred).all()
            out[step]=(pred,float(loss),sha256(np.r_[W.ravel(),B,a].tobytes()).hexdigest())
    return out

def one(m,daily):
    f=Path("input");tr=m.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(Path("."),38) if daily else tr.hourly(Path("."),54)
    t,y,p,q=[dt[k] for k in ("t","y","prior","additive" if daily else "cut")]
    assert len(t)==(1826 if daily else 43800) and max(t)<tr.END
    ht,hx=m.read("H1",f,tr.H1);step=tr.DAY if daily else tr.H1
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%step==0)]
    hist,valid=m.gather(ht,np.log(hx[:,3]),ts,step,1)
    yy=hist[:,-1]>hist[:,0];ix=np.searchsorted(ts,t)
    assert np.array_equal(ts[ix],t) and np.array_equal(yy[ix],y)
    mat,complete,active=m.make(ht,hx,ts-(2 if daily else 3)*step)
    trn=valid&complete&(ts<stamp("2017-01-01")-20*step)
    assert (trn&active).sum()>=40 and np.all(complete[ix])
    x=mat["front"];z=x[trn];mu=z.mean(0);sd=np.maximum(z.std(0),.02)
    u=np.clip((z-mu)/sd,-6,6);v=np.clip((x[ix]-mu)/sd,-6,6)
    pp=dict(base=q.copy(),ridge=np.clip(q+.5*m.fit(x,yy,trn,ix),0,1));extra={}
    for width in WIDTHS:
        bystep={s:[] for s in STEPS}
        for seed in SEEDS:
            for n,(pred,loss,digest) in train(u,v,yy[trn],width,seed).items():
                bystep[n].append(pred);label=f"w{width}_n{n}_s{seed}"
                extra[label]=dict(mse=loss,sha256=digest);pp[label]=np.clip(q+.5*pred,0,1)
        for n,vectors in bystep.items():
            label=f"w{width}_n{n}";pp[label]=np.clip(q+.5*np.mean(vectors,axis=0),0,1)
    pp["cross"]=pp["w32_n48"].copy()
    return dict(train_count=int(trn.sum()),monitor_count=len(t),source_sha256=tr.SOURCE,reference_sha256=base,model_dimensions={str(k):u.shape[1]*k+2*k for k in WIDTHS},training=extra,pooled=m.summary(t,y,p,pp))
if __name__=="__main__":
    print(json.dumps({tag:one(m,daily) for tag,m,daily in [('H1',h,False),('D1',d,True)]},indent=2,sort_keys=True))
