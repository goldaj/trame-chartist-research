from fractions import Fraction as F
import hashlib, json
from pathlib import Path
import numpy as np
from research.token_grammar.nestedcontrast_d1_763 import pack,check,fields,daily_fields,gather,read,tr

def main():
    check()
    root=Path("."); f=root/"input"
    tr.validate_minute_sources(f,root/"input-manifest.json")
    assert hashlib.sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(root,38)
    t,y,prior,twin=(dt[n] for n in ("t","y","prior","additive"))
    ref=root/"daily39/private_predictions.npz"
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as d:
        for name,val in zip(("t","y","prior","additive"),(t,y,prior,twin)):
            np.testing.assert_array_equal(d[name],val)
    assert len(t)==1826 and t.max()<tr.END and np.all(np.diff(t)==tr.DAY)
    ht,hx=read("H1",f,tr.H1); mt,mx=read("M1",f,60)
    stamp=int(np.datetime64("2013-01-01","s").astype(int))
    ts=ht[(ht>=stamp)&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1)
    ii=np.searchsorted(ts,t)
    np.testing.assert_array_equal(ts[ii],t)
    np.testing.assert_array_equal((old[:,-1]>old[:,0])[ii],y)
    end=ts-2*tr.DAY
    ok=daily_fields(ht,hx,mt,mx,end)[-1]
    op=daily_fields(ht,hx,mt,mx,end-tr.DAY)[-1]
    a,v=fields(mt,mx,end,1)
    a5,v5=fields(mt,mx,end,5)
    adj=(oo&ok&op&v&v5)[ii]
    z=adj&(pack(*a)[ii,0]>0)
    assert int(adj.sum())==1826 and int(z.sum())==144
    n=[int(sum(y==c)) for c in (0,1)]
    wrong=(twin>=prior)!=y
    weights=[F(1,2*k) for k in n]
    ba=1-sum(weights[int(c)] for c in y[wrong])
    def oracle(mask):
        e=[int(sum((y==c)&wrong&mask)) for c in (0,1)]
        repairs=sorted([w for w,k in zip(weights,e) for _ in range(k)],reverse=True)
        return dict(n=int(mask.sum()),e=e,cap=float(ba+sum(repairs)),cap14=float(ba+sum(repairs[:14])),cap144=float(ba+sum(repairs[:144])))
    medium=adj&(pack(*a5)[ii,0]>0); inverse=adj&(pack(*a,"inverse")[ii,0]>0)
    assert int(medium.sum())==153 and int(inverse.sum())==92
    paths=[Path("scratch_763"+s+"/private_predictions.npz") for s in ("a","b")]
    for path in paths:
        assert hashlib.sha256(path.read_bytes()).hexdigest()=="95372bbef0b3cd8cde34bfbaa7b1d8c6de4b611d5bc56d21e2111215e96acba0"
    names="full_short cross coarse_short coarse_long inverse_short inverse_long envelope_short envelope_long".split()
    with np.load(paths[0],allow_pickle=False) as rec:
        for label,val in zip(("t","y","prior","base","adjustable"),(t,y,prior,twin,adj)):
            np.testing.assert_array_equal(rec[label],val)
        repairs=np.stack([((rec[k]>=prior)==y)&wrong for k in names])
    union=repairs.any(axis=0)
    print(json.dumps(dict(twin=float(ba),m1=oracle(z),m5=oracle(medium),inverse=oracle(inverse),
        pair=oracle(z|medium),union_mask=oracle(z|medium|inverse),
        union_actual=oracle(union),actual_count={k:int(r.sum()) for k,r in zip(names,repairs)},
        unique_actual={k:int(sum(r&(repairs.sum(0)==1))) for k,r in zip(names,repairs)}),sort_keys=True))

if __name__=="__main__": main()
