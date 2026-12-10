"""Audit first passage under within-block permutation on exact minute closes."""
from itertools import product,permutations
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def scan(word):
    a=word.reshape(len(word),3,4)
    cum=word.cumsum(1)
    events=abs(cum)>=2
    close_actual=(events.argmax(1)//4+1)*events.any(1)
    pos=np.zeros(len(word),int);live=np.ones(len(word),bool)
    low=np.zeros(len(word),bool);high=low.copy();cut=np.zeros(len(word),int);amb=cut.copy();one=cut.copy()
    for j in range(3):
        q=a[:,j];p=(q>0).sum(1);m=(q<0).sum(1)
        low|=live&((pos-m)<=-2);high|=live&((pos+p)>=2)
        pos+=p-m;live&=abs(pos)<2
        ok0=low&high
        at=(amb==0)&ok0;amb[at]=j+1
        at=(cut==0)&ok0&~live;cut[at]=j+1
        at=(one==0)&~live&(low^high);one[at]=j+1
    return np.c_[cut,amb,close_actual,one]

def fixtures():
    for s in (-1,0,1):
        for w in product((-1,0,1),repeat=4):
            observed=set()
            for v in set(permutations(w)):
                p=s
                for m in v:
                    p+=m
                    if abs(p)>=2:break
                else:p=0
                observed.add(-1 if p<=-2 else 1 if p>=2 else 0)
            pred={q for q,ok in ((-1,s-w.count(-1)<=-2),(1,s+w.count(1)>=2),(0,abs(s+sum(w))<2)) if ok}
            assert observed==pred
    w=np.array([[1,-1,1,-1,-1,0,0,0,0,0,-1,0]])
    assert scan(w)[0].tolist()==[3,1,3,0]

def words(t,rows,end):
    grid=end[:,None]-60*np.arange(12,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,3]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all(1)&(p>0).all(1)
    x=np.diff(np.log(p[ok]),axis=1);w=(x>.0001).astype(int)-(x<-.0001).astype(int)
    return w,ok

def market(t,rows,end):
    w,ok=words(t,rows,end)
    z=scan(w)
    return dict(n=int(ok.sum()),n_total=len(end),closed=int((z[:,0]>0).sum()),ambiguous=int((z[:,1]>0).sum()),
                actual=int((z[:,2]>0).sum()),forced_single=int((z[:,3]>0).sum()),different_ambiguous=int((z[:,0]!=z[:,1]).sum()))
def run():
    fixtures();check_midnight(1577836800)
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    ht,hx=read("M1",f,60);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert a["t"].max()<tr.END and b["t"].max()<tr.END
    return dict(pins=pins,h1=market(ht,hx,a["t"]-3*tr.H1),d1=market(ht,hx,b["t"]-2*tr.DAY))
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
