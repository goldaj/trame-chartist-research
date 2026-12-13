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
    v5=fields(mt,mx,end,5)[-1]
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
    print(json.dumps(dict(twin=float(ba),eligible=int(adj.sum()),free=oracle(np.ones(len(t),bool)),nested=oracle(z),delayed=oracle(np.r_[False,z[:-1]]&adj)),sort_keys=True))

if __name__=="__main__": main()
