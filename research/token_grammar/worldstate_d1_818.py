"""D1-818: transfer the token-world grammar to the UTC-day grid."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="7320adc69f53905ba976cdfee9788f8760dedc3f"


from research.token_grammar.worldstate_h1_904 import terms,relation,rows,check

def symbol_score(t,blocks,train,ev):
    now=np.stack([m[:,4].astype(int)+1 for m in blocks],1)
    later=np.roll(now,-1,axis=0)
    same=np.r_[(t[1:]-t[:-1])==tr.DAY,False]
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
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,invalid,zeros,size=gold.load(Path("gold803/source"))
    grid=t[:,None]-2*tr.DAY-np.arange(6,-1,-1)*tr.DAY
    def make(h,z,lag=0):
        arr,valid,age=gold.on_grid(grid-lag,h,z,0)
        m=terms(arr);a=valid.all(1);m[~a]=0
        return m,a
    b,bok=make(ht[bv],hx[bv,3])
    e,eok=make(*rows(eb));e1,e1ok=make(*rows(eb),7*tr.DAY)
    g,gok=make(*rows(gb));g1,g1ok=make(*rows(gb),7*tr.DAY)
    cut=np.datetime64("2021-04-01","s").astype(int)
    weekday=t//tr.DAY%7;angle=weekday*(2*np.pi/7)
    clock=np.c_[np.sin(angle),np.cos(angle),b[:,0],e[:,0],1-bok,1-eok]
    two=np.c_[b,e];true=np.c_[two,relation(b,e)];lag=np.c_[two,relation(b,e1)]
    x,_,_=gold.on_grid(grid,ht[bv],hx[bv,3],0)
    gt,gp=rows(gb);z,_,_=gold.on_grid(grid,gt,gp,0)
    ratio=terms(x-z)
    diag={}
    for label,valid,frames,blocks in (
        ("two",bok&eok&e1ok,dict(btc=b,add=two,cross=true,lag=lag,clock=clock),(b,e)),
        ("three",bok&eok&e1ok&gok&g1ok,dict(btc=b,two_add=two,two_rel=true,two_lag=lag,
          add=np.c_[two,g],ratio=ratio,with_ratio=np.c_[two,g,ratio],clock=np.c_[clock,g[:,0],1-gok],
          cross=np.c_[two,g,relation(b,e),relation(b,g),relation(e,g)],
          lag=np.c_[two,g,relation(b,e1),relation(b,g1),relation(e,g1)]),(b,e,g))):
        train=valid&(t<cut-20*tr.DAY)
        ev=valid&(t>=cut)
        assert train.sum()>=90 and ev.sum()>=100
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
