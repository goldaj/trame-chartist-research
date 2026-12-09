"""Learn a frozen greedy pair dictionary on one corpus, decode a second."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as lookup,triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.token_grammar.worldstate_h1_904 import rows
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="40619d05e775bd74748116cec71f7e667e6c6c87"


def word(t,h,p):
    grid=t[:,None]-np.arange(9,-1,-1)*tr.H1
    x,good,_=lookup.on_grid(grid,h,p,0)
    d=np.round(np.diff(x,axis=1),12)
    high=(abs(d[:,-1])>np.median(abs(d[:,:-1]),axis=1)).astype(int)
    z=np.where(d[:,-1]<0,1+high,np.where(d[:,-1]>0,3+high,0))
    return z,good.all(1)


def dictionary(x,good):
    a=x[:-1]*5+x[1:]
    count=np.bincount(a[good],minlength=25)
    order=np.lexsort((np.arange(25),-count))
    return order[:6],count


def parse(x,d):
    n,w=x.shape
    out=np.zeros((n,12));start=np.zeros(n,int)
    lut=np.full(25,-1);lut[d]=np.arange(len(d))
    for j in range(w-1):
        a,b=x[:,j],x[:,j+1]
        run=start==j;k=lut[a*5+b]
        pair=run&(k>=0);single=run&~pair
        out[np.flatnonzero(pair),k[pair]]+=1
        out[np.flatnonzero(single),a[single]+6]+=1
        start+=pair*2+single
    out[:,11]=start
    return out


def check():
    x=np.array([[1,2,2,3]])
    d=np.array([7,13,20,21,24,0])
    road=parse(x,d)[0]
    assert road[0]==1 and road[1]==1 and road[11]==4
    np.testing.assert_array_equal(road,parse(np.c_[x,[1]],d)[0])
    second=parse(np.array([[1,2,3]]),d)[0]
    assert second[0]==1 and second[11]==2
    for _ in range(2):
        i,c=dictionary(np.array([1,4,0]),np.array([True,True]))
        assert i[:2].tolist()==[9,20]


def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=[dt[k] for k in ("t","y","prior","cut")]
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    eb={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    for m in MONTHS:
        info,v=load_month(Path("ethphase_sources"),m,False)
        assert info["sha256"]==pins[m] and not (eb.keys()&v.keys())
        eb.update(v)
    def stamp(x):return int(np.datetime64(x,"s").astype(int))
    z=np.arange(stamp("2020-01-01"),tr.END,tr.H1)
    b,bok=word(z,ht[bv],hx[bv,3]);e,eok=word(z,*rows(eb))
    train0=(z<stamp("2020-07-01"))&bok&eok
    same=z//tr.DAY
    adj=train0[1:]&train0[:-1]&(same[1:]==same[:-1])
    perm=e.copy();rng=np.random.default_rng(20261209)
    for day in np.unique(same[train0]):
        i=np.flatnonzero(train0&(same==day))
        perm[i]=perm[rng.permutation(i)]
    dicts={}
    for n,a in (("cross",e),("btc",b),("scramble",perm)):
        d,c=dictionary(a,adj);dicts[n]=dict(pairs=d.tolist(),pair_counts=c[d].tolist())
    grid=t[:,None]-3*tr.H1-np.arange(11,-1,-1)*tr.H1
    k=np.maximum(np.searchsorted(z,grid,side="right")-1,0)
    support=((z[k]==grid)&bok[k]&eok[k]).all(1)
    letters=b[k]
    train=support&(t>=stamp("2020-07-01")+20*tr.H1)&(t<stamp("2021-01-01")-20*tr.H1)
    ev=support&(t>=stamp("2021-01-01"))
    assert train.sum()>=720 and ev.any() and t[train].max()<grid[ev,-1].min()
    frames={n:parse(letters,np.array(a["pairs"]))/12 for n,a in dicts.items()}
    plain=np.stack([(letters[:,:-1]==j).sum(1)/12 for j in range(5)],1)
    frames["simple"]=np.c_[plain,np.full(len(t),11/12)]
    pred={"base":q.copy()};cuts={}
    for k,x in frames.items():
        pred[k]=q.copy();pred[k][ev]=np.clip(q[ev]+.5*fit(x,y,train,np.flatnonzero(ev)),0,1)
        if k!="simple":
            cuts[k]=dict(mean_compound_count=float((x[ev,:6].sum(1)*12).mean()),
                         mean_signs_consumed=float((x[ev,11]*12).mean()),
                         contexts_seen_with_compound=int((x[ev,:6].sum(1)>0).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=pins,dictionary_support=int(adj.sum()),
      dictionaries=dicts,cut_diagnostics=cuts,
      n_train=int(train.sum()),n_eval=int(ev.sum()),
      matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=ev,**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))
