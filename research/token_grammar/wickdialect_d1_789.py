"""D1-789: switch the next nonoverlapping clause using the last wick."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="99e551d92ee090e62c13d1475ee2916023e28f5b"
def scan(body,wick,step,mode):
    n,w=body.shape
    last=np.full(n,-1);q=np.ones(n,int);old=np.zeros(n);prev_rule=np.zeros(n)
    if mode=="opp":q[:]=-1
    token=np.zeros((n,6));count=np.zeros(n);switched=np.zeros(n,int)
    for k in range(w):
        s=body[:,k];hit=(s*old)==q
        token[hit]=np.c_[np.ones(n),count+1,s,np.full(n,k),(k-last)*step/60,q][hit]
        count[hit]+=1
        last[hit]=k
        prev_rule[:]=q
        if mode=="switch":q[hit]=np.where(s[hit]*wick[hit,k]==-1,-1,1)
        elif mode=="alternate":q[hit]*=-1
        switched+=q!=prev_rule
        old=np.where(hit,0,s)
    token[:,1]*=step/60
    token[:,3]=np.where(count>0,(w-1-last)*step/60,0)
    return token,switched


def check():
    b=np.array([[1,1,1,-1]])
    v=np.array([[0,-1,0,0]])
    z,c=scan(b,v,1,"switch")
    assert z[0,1]==2/60 and z[0,5]==-1 and c[0]==2
    assert scan(b,v,1,"repeat")[0][0,1]==1/60
    x,k=scan(np.c_[b,1],np.c_[v,1],1,"switch")
    assert x[0,3]==1/60
    np.testing.assert_equal(x[0,[0,1,2,4,5]],z[0,[0,1,2,4,5]])
    u=np.array([[1,1,0,1,1]])
    assert scan(u,u*0,1,"repeat")[0][0,1]==2/60


def parts(x,step):
    z=x.reshape(-1,60//step,step,5)
    o=z[:,:,0,0];c=z[:,:,-1,3]
    b=np.sign(np.round(np.log(c)-np.log(o),12))
    high=z[...,1].max(2);low=z[...,2].min(2)
    wick=np.sign(np.round((high+low-o-c)/o,12))
    return np.where(z[...,4].sum(2)>0,b,0),wick


def forms(ts,x,end):
    hits={k:np.zeros((len(end),6)) for k in ("full","coarse","repeat","opp","alternate")}
    switches={k:np.zeros(len(end),int) for k in hits}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        u=parts(x0,1);v=parts(x0,5)
        for k,r,st,mode in (("full",u,1,"switch"),("repeat",u,1,"repeat"),("opp",u,1,"opp"),
                             ("alternate",u,1,"alternate"),("coarse",v,5,"switch")):
            hits[k][s],switches[k][s]=scan(*r,st,mode)
    return hits,valid,switches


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
    a,v,sw=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    train_emissions={}
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(60*np.mean(qx[sel,3][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_token_age_minutes=age, total_switches={k:int(v[ii[adj]].sum()) for k,v in sw.items()}, treated_days={k:int((v[ii[adj]]>0).sum()) for k,v in sw.items()},
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
