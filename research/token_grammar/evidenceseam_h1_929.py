"""H1-929: first switch from one frozen probabilistic grammar to another."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="85f54c1ad9215e67366bc4ebee0425c50a49a67d"

def tables(x):
    out=[]
    k=3*x[:,:-1,0]+x[:,:-1,1]
    for i in range(2):
        a,b,c=np.ones(3),np.ones((3,3)),np.ones((9,3))
        y=x[:,1:,i]
        np.add.at(a,y,1);np.add.at(b,(x[:,:-1,i],y),1);np.add.at(c,(k,y),1)
        out.append((a/a.sum(),b/b.sum(1,keepdims=True),c/c.sum(1,keepdims=True)))
    return out

def increments(x,tab):
    k=3*x[:,:-1,0]+x[:,:-1,1]
    total=np.zeros((len(x),x.shape[1]-1,3))
    for i,(a,b,c) in enumerate(tab):
        y=x[:,1:,i]
        total+=np.log2(np.stack((a[y],b[x[:,:-1,i],y],c[k,y]),2))
    return total

def seam(d,step,first=False):
    cum=d.cumsum(1)
    lead=(cum>=2).astype(int)-(cum<=-2).astype(int)
    n,m=d.shape
    certified=lead!=0;y=certified.argmax(1);now=np.arange(n)
    ori=lead[now,y]
    hit=certified if first else (lead==-ori[:,None])&(ori[:,None]!=0)
    j=hit.argmax(1);closed=hit.any(1)
    x=np.c_[closed,(2+j)*step/30,(2+y)*step/30,ori,lead[now,j],
           cum[now,y],cum[now,j],cum[now,j]/(j+1)]
    x[~closed]=0
    return x

def verify():
    e=np.array([[1.,1.,-1.,-1.,-2.,1.]])
    r=seam(e,1)
    assert r[0,1]==6/30 and r[0,3:5].tolist()==[1,-1]
    assert not seam(e[:,:4],1).any()
    np.testing.assert_array_equal(r,seam(e[:,:5],1))
    x=np.array([[[0,1],[1,1],[2,1],[2,0],[1,2]]])
    a=tables(x)
    for row in a:
        for j in row:
            np.testing.assert_allclose(j.sum(-1),1)
    assert increments(x,a).shape==(1,4,3)

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,30//k,2),np.int8) for k in (1,5)}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        expected=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,expected),len(t)-1)
        v=x[ix]
        ok[s]=(t[ix]==expected).all(1)&np.isfinite(v).all((1,2))
        for k,r in mat.items():
            r[s]=(np.sign(np.round(fields(v,k),12))+1).astype(np.int8)
    return mat,ok

def run(out):
    verify();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    x,ok=make(mt,mx,ts-3*tr.H1)
    train0=ok&(ts<stamp("2015-01-01"))
    train=ok&oo&(ts>=stamp("2015-01-01"))&(ts<stamp("2017-01-01")-20*tr.H1)
    adj=ok[ii]&oo[ii]
    pred={"base":q.copy()};book={};over=None;closes={}
    decode={}
    for step,words in x.items():
        tab=tables(words[train0])
        op=increments(words,tab)
        decode[str(step)]={k:float(-op[ii[adj],:,j].mean()) for j,k in enumerate(("unigram","local","cross"))}
        a=op[:,:,2]-op[:,:,1];b=op[:,:,1]-op[:,:,0]
        modes={"cross":seam(a,1),"first":seam(a,1,True),"unigram":seam(b,1)} if step==1 else {"coarse":seam(a,5)}
        for k,r in modes.items():
            w=r[:,0]>0;c=w[ii]&adj;v=w&train
            pred[k]=q.copy()
            if v.sum()>=40 and c.any():pred[k][c]=np.clip(q[c]+.5*fit(r,yy,v,ii[c]),0,1)
            closes[k]=c
            book[k]=dict(train=int(v.sum()),eval=int(c.sum()),fitted=bool(v.sum()>=40 and c.any()),
                        median_min=float(np.median(r[ii[c],1])*30) if c.any() else None)
    overlap=closes["cross"]&closes["coarse"]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_lexicon=int(train0.sum()),n_train=int(train.sum()),
      closures=book,lexical_bits=decode,n_shared_closed=int(overlap.sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t,y=y,prior=p,support=adj,**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))
