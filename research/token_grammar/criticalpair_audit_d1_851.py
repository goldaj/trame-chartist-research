"""Audit structural aliases in the D1-850 boundary without fitting or predictions."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys
import numpy as np
from research.token_grammar import criticalpair_d1_850 as c
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read

def direct(a,b,c):
    def kind(x,y):
        if not all((*x,*y)):return 0
        if x[0]==y[0] and x[1]==-y[1]:return 1
        if x[1]==y[1] and x[0]==-y[0]:return 2
        return 0
    p,q=kind(a,b),kind(b,c)
    return p if p and q and p!=q else 0

def compressed(a,b,c):
    if not all((*a,*b,*c)) or a!=(-c[0],-c[1]) or b in (a,c):return 0
    return 1 if a[0]==b[0] else 2

def run(out):
    alphabet=list(product((-1,0,1),repeat=2))
    match=triples=0
    for a,b,v in product(alphabet,repeat=3):
        q=direct(a,b,v);m=compressed(a,b,v)
        assert q==m
        match+=int(bool(q));triples+=1
        if q:
            assert a==(-v[0],-v[1])
            assert b==((a[0],v[1]) if q==1 else (v[0],a[1]))
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    assert len(dt["t"])==1826 and dt["t"].max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    summary={}
    for step in (1,2):
        hit=complete=nonbinary=0;direction=[0,0]
        for end in dt["t"]-2*tr.DAY:
            expect=end-tr.H1*np.arange(23,-1,-1)
            ix=np.searchsorted(ht,expect)
            if (ix>=len(ht)).any() or not (ht[ix]==expect).all():continue
            complete+=1
            br,wr=c.block(hx[ix],step)
            sym=lambda v: (v>.2).astype(int)-(v<-.2).astype(int)
            b,w=sym(br),sym(wr)
            pairs=list(zip(b,w))
            j=next((k for k in range(2,len(pairs)) if compressed(*pairs[k-2:k+1])),None)
            result=c.parse(b,w,br,wr,step,"full")
            assert (j is not None)==bool(result[0])
            if j is not None:
                hit+=1
                assert result[1]==(j+1)*step/24
                k=compressed(*pairs[j-2:j+1]);assert result[2]==k/2
                direction[k-1]+=1
                nonbinary+=int(not all(pairs[j]))
                assert (result[5],result[6])==(-b[j],-w[j])
        summary[str(step)]={"complete":complete,"closed":hit,"order_counts":direction,"nonbinary_closures":nonbinary}
    d={"source":tr.SOURCE,"reference":ref,"triples":triples,"triggering_triples":match,
       "cohort":len(dt["t"]),"results":summary,"fits":0,"code_sha256":sha256(Path(__file__).read_bytes()).hexdigest()}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
