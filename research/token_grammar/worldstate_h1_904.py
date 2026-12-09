"""H1-904: assemble and score recoverable market words on one UTC grid."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="6b36d4eccb1f01ac1df61a78e9309b7640295439"


def terms(p):
    u=np.round(np.diff(p,axis=1),12);s=np.sign(u)
    ok=s[:,:-1]*s[:,1:]<0
    j=ok.argmax(1)+1;cut=ok.any(1)
    w=np.arange(u.shape[1])[None,:]<=j[:,None]
    mag=abs(u)
    efficiency=lambda a,b:np.divide(a,b,out=np.zeros_like(a),where=b>0)
    prefix=efficiency((w*u).sum(1),(w*mag).sum(1));prefix[~cut]=0
    direction=s[np.arange(len(s)),j]*cut
    return np.c_[cut,np.where(cut,(j+1)/6,0),direction,prefix,s[:,-1],efficiency(u.sum(1),mag.sum(1))]


def relation(a,b):
    joint=(a[:,0]*b[:,0]);gap=(a[:,1]-b[:,1])*joint
    return np.c_[a[:,4]*b[:,4],joint,np.sign(gap),gap,a[:,5]*b[:,5]]


def check():
    x=np.array([[0.,1.,0.,1.,2.,3.,1.]])
    a=terms(x)
    q=terms(np.c_[x[:,:3],[[2.,2.,2.,2.]]])
    np.testing.assert_array_equal(a[:,:4],q[:,:4])
    assert a[0,0]==1 and a[0,1]==2/6 and a[0,2]==-1
    assert not terms(np.arange(7.)[None,:])[0,0]
    z=np.c_[a,q,relation(a,q)]
    np.testing.assert_array_equal(z[:,:6],a);np.testing.assert_array_equal(z[:,6:12],q)
    b,v,k=gold.on_grid(np.array([2]),np.array([3,5]),np.array([20.,21.]),0)
    assert not v[0]


def rows(book):
    t=np.array(sorted(book))
    assert t.max()<=tr.END
    return t,np.array([book[i] for i in t])


def symbol_score(t,blocks,train,ev):
    now=np.stack([m[:,4].astype(int)+1 for m in blocks],1)
    later=np.roll(now,-1,axis=0)
    same=np.r_[(t[1:]-t[:-1])==tr.H1,False]
    a=train&np.roll(train,-1)&same
    b=ev&np.roll(ev,-1)&same
    assert a.sum()>=100 and b.sum()>=100
    key=now@(3**np.arange(now.shape[1]))
    out=[]
    for i in range(now.shape[1]):
        future=later[:,i];own=now[:,i]
        marginal=np.bincount(future[a],minlength=3)+1
        self_=np.ones((3,3),float);joint=np.ones((3**now.shape[1],3),float)
        np.add.at(self_,(own[a],future[a]),1)
        np.add.at(joint,(key[a],future[a]),1)
        p0=marginal[future[b]]/marginal.sum()
        p1=self_[own[b],future[b]]/self_[own[b]].sum(1)
        o=joint[key[b]];p2=o[np.arange(len(o)),future[b]]/o.sum(1)
        p2=np.where(o.sum(1)>3,p2,p1)
        bits=lambda x:float(-np.log2(x).mean())
        out.append(dict(marginal_bits=bits(p0),own_last_bits=bits(p1),joint_last_bits=bits(p2)))
    return dict(train_transitions=int(a.sum()),eval_transitions=int(b.sum()),blocks=out)


def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,invalid,zeros,size=gold.load(Path("gold803/source"))
    grid=t[:,None]-3*tr.H1-np.arange(6,-1,-1)*tr.H1
    def make(h,z,lag=0):
        arr,valid,age=gold.on_grid(grid-lag,h,z,0)
        m=terms(arr);a=valid.all(1);m[~a]=0
        return m,a
    b,bok=make(ht[bv],hx[bv,3])
    e,eok=make(*rows(eb));e1,e1ok=make(*rows(eb),tr.DAY)
    g,gok=make(*rows(gb));g1,g1ok=make(*rows(gb),tr.DAY)
    cut=np.datetime64("2021-01-01","s").astype(int)
    hour=t//3600%24;angle=hour*(2*np.pi/24)
    clock=np.c_[np.sin(angle),np.cos(angle),b[:,0],e[:,0],1-bok,1-eok]
    two=np.c_[b,e];true=np.c_[two,relation(b,e)];lag=np.c_[two,relation(b,e1)]
    diag={}
    for label,valid,frames,blocks in (
        ("two",bok&eok&e1ok,dict(btc=b,add=two,cross=true,lag=lag,clock=clock),(b,e)),
        ("three",bok&eok&e1ok&gok&g1ok,dict(btc=b,two_add=two,two_rel=true,two_lag=lag,
          add=np.c_[two,g],clock=np.c_[clock,g[:,0],1-gok],
          cross=np.c_[two,g,relation(b,e),relation(b,g),relation(e,g)],
          lag=np.c_[two,g,relation(b,e1),relation(b,g1),relation(e,g1)]),(b,e,g))):
        train=valid&(t<cut-20*tr.H1)
        ev=valid&(t>=cut)
        assert train.sum()>=720 and ev.sum()>=100
        assert t[train].max()<grid[ev,-1].min()
        pp={"base":q.copy()}
        for k,r in frames.items():
            pp[k]=q.copy();pp[k][ev]=np.clip(q[ev]+.5*fit(r,y,train,np.flatnonzero(ev)),0,1)
        s=summary(t,y,p,pp)
        f=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()})
        diag[label]=dict(n_train=int(train.sum()),n_eval=int(ev.sum()),pooled=s,matched=f,
          closures=[int(k[ev,0].sum()) for k in blocks],widths={k:r.shape[1] for k,r in frames.items()},
          next_sign=symbol_score(t,blocks,train,ev))
        out.mkdir(parents=True,exist_ok=True)
        np.savez_compressed(out/(label+"_private.npz"),t=t,y=y,prior=p,support=ev,**pp)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,paxg_pins=gpins,
      paxg_zero_volume_exclusion=zeros,paxg_invalid_exclusion=invalid,paxg_source_bytes=size,experiment=diag)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
