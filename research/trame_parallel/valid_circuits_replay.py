"""Stream replay of D1-936 price/volume cycle boundaries (no training)."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.circuits_d1_936 import make, W
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN="ae7e06ed1dd2385d4f8ecd31225602addbd2f6cc4d67e3a33ebca2172f964737"

def replay(rows):
    assert len(rows)==W+1
    edge=set(); first={"front":0,"loose":0,"one":0};prev=None
    for i,((_,old),(body,v)) in enumerate(zip(rows,rows[1:]),1):
        dv=np.log(v)-np.log(old)
        if body==0 or dv==0:continue
        z=(int(body>0)<<1)|int(dv>0)
        if prev is not None and prev!=z:edge.add((prev,z))
        prev=z
        cycles=[{a,b} for a,b in edge if a<b and (b,a) in edge]
        if len(cycles) and not first["one"]:first["one"]=i
        if len(cycles)>=2 and not first["loose"]:first["loose"]=i
        if any(c.isdisjoint(d) for c in cycles for d in cycles) and not first["front"]:first["front"]=i
    return first

def run():
    base=Path(".");f=base/"input";assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pred=Path("experiments-local/circuits_d1_936/a/private_predictions.npz")
    assert sha256(pred.read_bytes()).hexdigest()==PIN
    with np.load(pred,allow_pickle=False) as d:t=d["t"]
    assert len(t)==1826 and (np.diff(t)==tr.DAY).all() and (t%tr.DAY==0).all() and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);assert ht.max()<=tr.END
    lo=t[0]-(W+3)*tr.DAY
    buckets={}
    for ts,r in zip(ht,hx,strict=True):
        if not lo<=ts<=t[-1]-2*tr.DAY:continue
        u=int((ts+tr.DAY-1)//tr.DAY*tr.DAY)
        buckets.setdefault(u,[]).append((ts,r))
    days={}
    for u,b in buckets.items():
        if [ts for ts,_ in b]!=list(range(u-23*tr.H1,u+1,tr.H1)):continue
        r=np.stack([r for _,r in b]);vol=r[:,4].sum()
        if not np.isfinite(r[[0,-1]][:,[0,3]]).all() or not (r[0,0]>0 and r[-1,3]>0 and vol>0):continue
        days[u]=(np.log(r[-1,3]/r[0,0]),vol)
    mat,ok,_=make(ht,hx,t-2*tr.DAY)
    out={}
    for i,end in enumerate(t-2*tr.DAY):
        seq=[days.get(end-j*tr.DAY) for j in range(W,-1,-1)]
        check=all(x is not None for x in seq)
        assert bool(ok[i])==check
        if not check:continue
        s=replay(seq)
        for k,r in s.items():assert int(round(mat[k][i,-4]*W))==r
        y=str(np.datetime64(int(t[i]),"s"))[:4]
        m=out.setdefault(y,{"complete":0,"front":0,"first_unchanged_vs_loose":0,"front_late_vs_loose":0,"one":0})
        m["complete"]+=1;m["front"]+=s["front"]>0;m["one"]+=s["one"]>0
        m["first_unchanged_vs_loose"]+=s["front"]>0 and s["front"]==s["loose"]
        m["front_late_vs_loose"]+=s["front"]>s["loose"]>0
    return out

if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
