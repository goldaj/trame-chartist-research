"""D1-771: alternation against persistence on independent 3- and 5-minute grids."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="4c943cfbd5cae09f1b600a07f845c793bf0830f4"
def vote(q3,q5):
    fast=q3[...,-1]
    slow=q5[...,-1]
    return (fast!=0)&(q3[...,0]==fast)&(q3[...,1]==-fast)&(slow!=0)&(q5==slow[...,None]).all(-1),fast,slow

def cut(fast,slow,step=5,mode="full"):
    n,w,_=fast.shape
    out=np.zeros((n,5))
    minute=np.arange(1,61)
    i=minute//3;j=minute//step
    use=(i>=3)&(j>=3)&((minute%3==0)|(minute%step==0))
    if mode=="joint":use&=(minute%3==0)&(minute%step==0)
    # This array index gathers only triplets of fully closed bars.
    offsets=np.array([-3,-2,-1])
    q3=fast[:,:,i[use,None]+offsets]
    q5=slow[:,:,j[use,None]+offsets]
    fits,a,b=vote(q3,q5)
    if mode!="plain":fits&=a==-b
    mask=fits.reshape(n,-1)
    first=mask.argmax(1);hit=mask.any(1)
    j0=first%use.sum();hour=first//use.sum()
    mod=minute[use][j0]
    direction=b.reshape(n,-1)[np.arange(n),first]
    out[hit]=np.c_[hit,(hour*60+mod)/1440,direction,mod%3/6,mod%step/6][hit]
    return out


def check():
    q3=np.array([[[1,-1,1]]]);q5=np.array([[[-1,-1,-1]]])
    z,a,b=vote(q3,q5)
    assert (z&(a==-b)).all()
    assert not vote(q3,q5*0)[0].any()
    f=np.array([[[1,-1,1,-1,1,-1]+[0]*14]])
    s=np.array([[[-1,-1,-1]+[0]*9]])
    c=cut(f,s)
    assert c[0,0]==1 and c[0,1]==15/1440 and c[0,2]==-1
    f[0,0,-1]=1;s[0,0,-1]=1
    np.testing.assert_array_equal(c,cut(f,s))


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","plain","joint")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(1439,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix].reshape(-1,24,60,5)
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2,3))
        def direction(step):
            r=x0.reshape(-1,24,60//step,step,5)
            return np.sign(np.round(np.log(r[:,:,:,-1,3]/r[:,:,:,0,0]),12))
        fast=direction(3);s5=direction(5);s6=direction(6)
        for key,z,step,mode in (("full",s5,5,"full"),("coarse",s6,6,"full"),("plain",s5,5,"plain"),("joint",s5,5,"joint")):
            hits[key][s]=cut(fast,z,step,mode)
    return hits,valid

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(1440*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
