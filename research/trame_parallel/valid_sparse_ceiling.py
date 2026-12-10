"""Exact BA ceiling of selective closed-word corrections against fixed references."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar import formcube_h1_945 as fc, bitgain_h1_944 as bg
from research.token_grammar import chordtri_d1_858 as ct, wickshield_d1_860 as ws

SPECS=(
 ("formcube945",fc.make,3*tr.H1,43800,464,"64163b755b195d597da4c556040a38f7ddd0fd1a55e75fbbee5ba86b5c49ee68"),
 ("bitgain944",bg.make,3*tr.H1,43800,4194,"30285f0d2624fc0fdba72ca659457843f0d87bf12c99a22504ff0fab13cc0a64"),
 ("chordtri858",ct.forms,2*tr.DAY,1826,45,"31c53be56a3d4d339d427af257bf068afd822840da2e4b2942ecb069d63a1dd6"),
 ("wickshield860",ws.forms,2*tr.DAY,1826,314,"54053cefb97a6292828bfef4c2ac52eb9c5a80dee512eafc156315a11e0bb643"),
)

def evaluate(y,p,hit):
    bad=(p!=y)
    group=(y,~y)
    sizes=np.array([k.sum() for k in group])
    active=np.array([(k&bad&hit).sum() for k in group])
    inactive=np.array([(k&bad&~hit).sum() for k in group])
    w=.5/sizes; base=1-float((active+inactive)@w)
    ceil=1-float(inactive@w)
    assert np.isclose(ceil,base+active@w)
    rem=max(0.,.6-ceil); extra=0
    for j in np.argsort(-w):
        x=min(inactive[j],int(np.ceil(max(0.,rem-1e-12)/w[j])))
        rem-=x*w[j];extra+=x
    assert rem<=1e-10
    return dict(n=len(y),n_active=int(hit.sum()),base=base,perfect_on_active_ceiling=ceil,
                active_errors=active.tolist(),outside_errors=inactive.tolist(),min_extra_corrections=int(extra))

def main():
    s=evaluate(np.array([1,1,0,0],bool),np.array([0,1,0,1],bool),np.array([0,1,1,1],bool))
    assert s['base']==.5 and s['perfect_on_active_ceiling']==.75 and not s['min_extra_corrections']
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1);out={}
    for name,make,lag,n,count,pin in SPECS:
        path=Path("experiments-local")/name/"a/private_predictions.npz"
        assert sha256(path.read_bytes()).hexdigest()==pin
        with np.load(path,allow_pickle=False) as d:
            t=d['t'];assert len(t)==n and np.all(t[:-1]<t[1:]) and t.min()>=int(np.datetime64('2017-01-01','s').astype(int)) and t.max()<tr.END
            z,good=make(ts,raw,t-lag)
            hit=(z['full'][:,0]>0)&d['adjustable']&good
            assert hit.sum()==count
            np.testing.assert_array_equal(d['base'][~hit],d['cross'][~hit])
            out[name]=evaluate(d['y'],d['base']>d['prior'],hit)
            out[name]['archive_sha256']=pin
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
