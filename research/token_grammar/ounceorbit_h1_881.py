"""H1-881: first full ordered cycle of return quadrants."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="3cfb726bd94d6bfef499ae284fd1a2f1395c4627"


def glyph(b,g,ret,mode):
    n,w=b.shape;R=np.arange(n)
    chars=np.where(b>0,np.where(g>0,0,3),np.where(g>0,1,2))
    valid=(b!=0)&(g!=0)
    out=np.zeros((n,6));last=np.full(n,-1);begin=np.zeros(n,int)
    start=np.full(n,-1);orient=np.zeros(n,int);moves=np.zeros(n,int);mask=np.zeros(n,int)
    sums=np.c_[np.zeros(n),np.cumsum(ret,axis=1)]
    for j in range(w):
        a=valid[:,j];q=chars[:,j];add=1<<q
        fresh=a&(last<0)
        step=(q-last)%4
        adj=a&(last>=0)&((step==1)|(step==3))
        d=np.where(step==1,1,-1)
        if mode=="unordered":
            begin[fresh]=j;start[fresh]=q[fresh];mask[fresh]=0
            mask[a]|=add[a]
            hit=a&(start==q)&(mask==15)
            marker=np.zeros(n)
        else:
            passed=adj&(d==orient)
            new=adj&~passed
            begin[new]=j-1;start[new]=last[new];moves[new]=0;orient[new]=d[new]
            moves[adj]+=1
            hit=adj&(moves==4)&(start==q)
            reset=~a|(a&(last>=0)&(step==2))
            moves[reset]=0;orient[reset]=0
            marker=orient
        hit&=out[:,0]==0
        out[hit]=np.c_[np.ones(n),np.full(n,(j+1)/10),marker,np.sign(b[:,j]),np.sign(g[:,j]),
            np.tanh(100*(sums[:,j+1]-sums[R,begin])/np.maximum(1,j+1-begin))][hit]
        last=np.where(a,q,-1)
    return out


def check():
    b=np.array([[1.,-1.,-1.,1.,1.,-1.]])
    g=np.array([[1.,1.,-1.,-1.,1.,-1.]])
    z=glyph(b,g,b-g,"full")
    assert z[0,1]==.5 and z[0,2]==1
    np.testing.assert_array_equal(z,glyph(b[:,:5],g[:,:5],(b-g)[:,:5],"full"))
    assert not glyph(b[:,[0,2,1,3,4]],g[:,[0,2,1,3,4]],(b-g)[:,[0,2,1,3,4]],"full").any()


def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    grid=t[:,None]-3*tr.H1-tr.H1*np.arange(11,-1,-1)
    bt,bp,gt,gp,src=ref.build(root)
    b,bo,_=ref.on_grid(grid,bt,bp,0);g,go,_=ref.on_grid(grid,gt,gp,0)
    ok=(bo&go).all(1)
    assert grid[ok].min()>=int(np.datetime64("2020-09-01","s").astype(int))
    u=np.round(np.diff(b,axis=1),12);v=np.round(np.diff(g,axis=1),12)
    B=u[:,1:];G=v[:,1:]
    data=dict(cross=glyph(B,G,B-G,"full"),unordered=glyph(B,G,B-G,"unordered"),
              lag=glyph(B,v[:,:-1],B-v[:,:-1],"full"),btc=glyph(B,u[:,:-1],B,"full"))
    cut=int(np.datetime64("2021-01-01","s").astype(int))
    train=ok&(t<cut-20*tr.H1);mon=ok&(t>=cut)
    pred={"base":q.copy()};counts={};fits={}
    for name,x in data.items():
        closed=x[:,0]>0
        a=train&closed;ev=mon&closed
        counts[name]=[int(a.sum()),int(ev.sum())]
        use=a.sum()>=60 and mon.sum()>=720 and ev.any()
        fits[name]=bool(use)
        pred[name]=q.copy()
        if use:pred[name][ev]=np.clip(q[ev]+.5*fit(x,y,a,np.flatnonzero(ev)),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_train=int(train.sum()),n_monitor=int(mon.sum()),
      counts=counts,fits=fits,**src)
    if mon.any():result["matched"]=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pred.items()})
    result["pooled"]=summary(t,y,p,pred)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=mon,**pred)


if __name__=="__main__":
    run(Path(sys.argv[1]))
