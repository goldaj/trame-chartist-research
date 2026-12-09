"""D1-776: first odd cycle in a graph of closed candle letters."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="4cb70110186079fe6092a6d15d35cdd0dbd60adf"
def distance(graph,a,b):
    considered={a}
    q=[a]
    for k in range(1,6):
        new=set()
        for v in q:new.update(graph[v]-considered)
        if b in new:return k
        if not new:break
        q=new;considered.update(new)
    return 0


def parse(word,step,mode):
    graph=[set() for _ in range(6)]
    used={int(word[0])}
    for k,(a,b) in enumerate(zip(word[:-1],word[1:]),start=1):
        a,b=int(a),int(b);used.add(b)
        if a==b or b in graph[a]:continue
        d=distance(graph,a,b)
        hit=(d>0) if mode=="any" else (d==2) if mode=="triangle" else (d>0 and d%2==0)
        if hit:return [1,(k+1)*step/30,(d+1)/6,b//2-1,len(used)/6]
        graph[a].add(b);graph[b].add(a)
    return [0,0,0,0,0]


def check():
    a=[0,1,2,3,0]
    b=[0,1,2,3,4,0]
    assert parse(a,1,"any")[0]==1 and parse(a,1,"odd")[0]==0
    assert parse(b,1,"odd")[2]==5/6 and parse(b,1,"triangle")[0]==0
    assert parse(b,1,"odd")==parse(b+[1,3],1,"odd")


def word(x,s):
    z=x.reshape(-1,60//s,s,5)
    vol=z[:,:,:,4].sum(2)
    w=30//s
    q=vol[:,w:]>np.median(vol[:,:w],axis=1,keepdims=True)
    b=np.sign(np.round(np.log(z[:,w:,-1,3]/z[:,w:,0,0]),12)).astype(int)
    return 2*(b+1)+q


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","any","triangle")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        w=word(x0,1);u=word(x0,5)
        for k,r,st,mode in (("full",w,1,"odd"),("coarse",u,5,"odd"),("any",w,1,"any"),("triangle",w,1,"triangle")):
            hits[k][s]=[parse(p,st,mode) for p in r]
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
        counts[name]=int(closed.sum());age[name]=float(30*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,first_non_triangle=int((a["full"][ii[adj],2]>.5).sum()),different_time_vs_triangle=int((a["full"][ii[adj],1]!=a["triangle"][ii[adj],1]).sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
