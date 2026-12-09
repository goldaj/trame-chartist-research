"""Diagnostic H1-817: observed return to a joint state."""
import json,sys
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="85b7201285dbe319ab6ca6e1b9588b4d8f095507"


def loops(seq):
    stack=[]; at={}; events=[]; last=None
    for i, s in enumerate(seq):
        if s is None:
            stack.clear(); at.clear(); last=None
            continue
        if s==last: continue
        last=s
        if s in at:
            j=at[s]
            cycle=stack[j:]
            area=sum(a[0]*b[1]-a[1]*b[0] for (a,_),(b,_) in zip(cycle,cycle[1:]+cycle[:1]))
            events.append((i,i-cycle[0][1],len(cycle),area))
            for v,_ in stack[j+1:]: del at[v]
            del stack[j+1:]
            stack[j]=(s,i)
        else:
            at[s]=len(stack)
            stack.append((s,i))
    return events,[s for s,_ in stack]


def check():
    a,b,c,d,e=(-1,0),(0,0),(1,0),(0,1),(1,1)
    aa=[a,b,c,d,b,e]; bb=[a,b,d,c,b,e]
    assert sorted(aa)==sorted(bb)
    assert loops(aa)==([(4,3,3,1)],[a,b,e])
    assert loops(bb)==([(4,3,3,-1)],[a,b,e])
    assert loops(aa[:5])[0]==loops(aa+[b,c,b])[0][:1]
    assert not loops([b,b,b])[0] and not loops([a,b,c,None,d,b])[0]
    assert loops([a,b,a])[0][0][-1]==0


def flags(event):
    return [bool(event),any(z[2]>=3 for z in event),any(z[3] for z in event),
            any(z[3]>0 for z in event),any(z[3]<0 for z in event),
            any(z[3]>0 for z in event) and any(z[3]<0 for z in event)]


def run():
    check()
    pins=tr.validate_minute_sources(Path("input"),Path("input-manifest.json"))
    t,x=read("M1",Path("input"),60)
    k=np.flatnonzero((t%3600==0)&(t>1356998400)&(np.arange(len(t))>=60))
    ii=k[:,None]-np.arange(60,-1,-1)
    ok=np.all(t[ii]==t[k,None]-60*np.arange(60,-1,-1),axis=1)
    k,ii=k[ok],ii[ok]
    lp=np.log(x[ii,3])
    active=(x[ii[:,1:],4]>0).sum(axis=1)>=30
    groups=np.where(t[k]<=1420070400,0,np.where(t[k]<=1483228800,1,2))
    names=["2013–14","2015–16","2017–21"]
    cols=["retour","trois_sommets","aire_non_nulle","aire_positive","aire_negative","deux_signes"]
    result={}
    for step in (1,5):
        seq=lp[:,::step]
        level=np.rint((seq[:,1:]-seq[:,:1])/.001).astype(int)
        diff=np.diff(seq,axis=1)
        vel=(diff>.0001).astype(int)-(diff<-.0001).astype(int)
        f=np.empty((len(k),2,len(cols)),bool)
        for i,(l,v) in enumerate(zip(level.tolist(),vel.tolist())):
            f[i,0]=flags(loops(list(zip(l,v)))[0])
            f[i,1]=flags(loops([(z,0) for z in l])[0])
        for g,name in enumerate(names):
            for pop,mask in [("toutes",groups==g),("volume_ge_50pct",(groups==g)&active),
                             ("volume_lt_50pct",(groups==g)&~active)]:
                result[f"{step}m/{name}/{pop}"]={"n":int(mask.sum()),"joint":dict(zip(cols,f[mask,0].sum(0).tolist())),
                                               "prix":dict(zip(cols,f[mask,1].sum(0).tolist()))}
    return {"protocol":PROTOCOL,"source":pins,"synthetic":"passed","pools":result,"eligible":len(k)}
if __name__=="__main__":
    Path(sys.argv[1]).write_text(json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False)+"\n")
