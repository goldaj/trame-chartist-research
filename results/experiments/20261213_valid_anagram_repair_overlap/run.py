"""D1-739: age and sample count ablation with fixed ANAGRAMCUT."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="9f465b709b8928e5ace076b0f5a635e8fa533d24"
from research.token_grammar.anagramcut_d1_732 import pack,check,daily_fields
def uniform(mask,n):
    ii=np.flatnonzero(mask)
    assert 0<n<=len(ii)
    ix=ii[((np.arange(n)*2+1)*len(ii))//(2*n)]
    assert len(np.unique(ix))==n
    out=np.zeros(len(mask),bool);out[ix]=True
    return out


def check_uniform():
    m=np.array([0,1,1,0,1,1],bool)
    np.testing.assert_array_equal(uniform(m,4),m)
    assert np.flatnonzero(uniform(m,2)).tolist()==[2,5]


def run(out):
    check();check_uniform();root=Path(".");f=root/"input"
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
    s,a,b,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];sel=ii[adj];pp={"base":q.copy()}
    assert (short.sum(),rich.sum(),adj.sum())==(705,1433,1826)
    ancient=rich&~short
    mix=uniform(ancient,352)|uniform(short,353)
    train_sets=dict(short=short,full=rich,old_only=uniform(ancient,705),blend=mix,uniform=uniform(rich,705))
    x=pack(b)
    def score(train):
        z=q.copy();z[adj]=np.clip(q[adj]+.5*fit(x,yy,train,sel),0,1)
        return ba(z)
    def ba(z):
        d=z>p
        return float((np.mean(d[y])+np.mean(~d[~y]))/2)
    def pick(mask,n,rng,blocks):
        idx=np.flatnonzero(mask)
        if blocks:
            b=ts[idx]//(14*tr.DAY)
            arr=np.concatenate([idx[b==v] for v in rng.permutation(np.unique(b))])
        else:
            arr=rng.permutation(idx)
        out=np.zeros(len(ts),bool);out[arr[:n]]=1
        assert out.sum()==n and np.all(mask[out])
        return out
    old_exp=json.loads(Path(sys.argv[1]).read_text())
    base_dec=q>p
    def certainty(d):
        return float((d[y].mean()+(~d[~y]).mean())/2)
    assert certainty(base_dec)==old_exp['twin']
    rep={}
    unions={}
    for name,blocks in [('blocks',True),('dates',False)]:
        choices=[]
        for j in range(12):
            rng=np.random.default_rng(2026121300+j)
            train=pick(ancient,352,rng,blocks)|pick(short,353,rng,blocks)
            assert train.sum()==705 and np.sum(train&ancient)==352
            z=q.copy();z[adj]=np.clip(q[adj]+.5*fit(x,yy,train,sel),0,1)
            assert certainty(z>p)==old_exp['groups'][name]['by_seed'][j]
            choices.append(z>p)
        neq=np.sum(np.array(choices)!=base_dec,axis=0)
        err=base_dec!=y
        repair=(neq>0)&err
        unions[name]=repair
        rep[name]=dict(union=int(repair.sum()),repair_quorum=int(((neq>=7)&err).sum()),harm_quorum=int(((neq>=7)&~err).sum()),ba_quorum=certainty(np.logical_xor(base_dec,neq>=7)),ceiling=certainty(np.where(repair,y,base_dec)))
    v=q.copy();v[adj]=np.clip(q[adj]+.5*fit(x,yy,rich,sel),0,1)
    assert certainty(v>p)==old_exp['full']
    rr=(v>p)!=base_dec
    rr &= base_dec!=y
    unions['long']=rr
    print(json.dumps(dict(n=len(y),refs=rep, overlaps={a+'_'+b:int((u&w).sum()) for a,u in unions.items() for b,w in unions.items()}, oracle_all=certainty(np.where(np.any(list(unions.values()),axis=0),y,base_dec)), baseline=certainty(base_dec)),sort_keys=True))
if __name__=="__main__":
    run(None)
