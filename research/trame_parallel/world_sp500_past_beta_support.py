"""When does past-only hedge scaling change the signed BTC-minus-index token?"""
from collections import Counter
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as candles
from research.trame_parallel.world_sp500_reopen import read,PIN,clock
def inputs(path):
    s,_=read(path);dates=sorted(s)
    root=Path("input");assert sha256(tr.files(root,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,v=candles("H1",root,tr.H1);btc=dict(zip(ts.tolist(),v[:,3].tolist(),strict=True))
    out=[]
    for a,b in zip(dates,dates[1:]):
        ta,tb=clock(a),clock(b)
        if ta not in btc or tb not in btc or min(btc[ta],btc[tb])<=0:continue
        out.append((ta,tb,np.log(btc[tb]/btc[ta]),np.log(s[b]/s[a])))
    return out
def tokens(rows,k,regular_only):
    hist=[];out={}
    for a,b,x,y in rows:
        usual=23*3600<=b-a<=25*3600
        if len(hist)>=k:
            X,Y=np.array(hist[-k:]).T
            v=Y.var()
            if v>1e-10:
                beta=float(np.clip(np.dot(X-X.mean(),Y-Y.mean())/(k*v),-4,4))
                sign=lambda z:int(z>.001)-int(z<-.001)
                out[b]=(usual,sign(x-y),sign(x-beta*y),beta)
        if usual or not regular_only:hist.append((x,y))
    return out
def run(path):
    R=inputs(path);outs={"w20":tokens(R,20,False),"w60":tokens(R,60,False),"w60_regular":tokens(R,60,True)}
    times=sorted(set.intersection(*(set(z) for z in outs.values())))
    end=times[len(times)//2];altR=[(a,b,x+(100 if b>end else 0),y) for a,b,x,y in R]
    for k,n,b in [("w20",20,False),("w60",60,False),("w60_regular",60,True)]:
        a=tokens(altR,n,b)
        assert all(a[t]==outs[k][t] for t in times if t<=end)
    allrows={}
    for k,o in outs.items():
        allrows[k]={}
        for label,flag in [("ordinary",True),("other",False)]:
            v=[o[t][1:] for t in times if o[t][0]==flag]
            allrows[k][label]={"n":len(v),"changed":sum(a!=b for a,b,_ in v),"strict_opposition":sum(a*b<0 for a,b,_ in v),
                           "beta_median":float(np.median([w for _,_,w in v]))}
    disagree=sum(outs["w60"][t][2]!=outs["w60_regular"][t][2] for t in times)
    return dict(paired_intervals=len(R),shared_intervals=len(times),different_60_vs_regular=disagree,counts=allrows,sp500_sha256=PIN,btc_sha256=tr.SOURCE,fit_to_target=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
