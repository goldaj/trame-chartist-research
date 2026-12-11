"""Measure causal reset support for adaptive dictionary on closing grids."""
import json,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.triscope import validate_minute_sources
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
M=np.array([[0,1],[0,2],[3,0],[0,2]])
def ends(bits):
    n,k=bits.shape
    S=np.tile(np.arange(4),(n,1));t=np.zeros(n,int);state=np.zeros(n,int)
    for i in range(k):
        S=M[S,bits[:,i,None]]
        x=(S==S[:,:1]).all(1)&(t==0)
        t[x]=i+1;state[x]=S[x,0]
    return t,state
def run():
    assert ends(np.array([[0,1,1,1,0],[1,1,1,1,1]]))[0].tolist()==[5,0]
    root=Path(".");f=root/"input"
    pins=validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,60);ht,hx=read("H1",f,tr.H1);out={}
    for name,get,t,x,lag,step,orig,pad in [("H1",lambda:tr.hourly(root,54),mt,mx,3*tr.H1,900,ht,20*tr.H1),("D1",lambda:tr.daily_record(root,38),ht,hx,2*tr.DAY,6*tr.H1,ht[ht%tr.DAY==0],20*tr.DAY)]:
        ev,ref=get();o=ev["t"];assert o.max()<tr.END
        d=lambda s:int(np.datetime64(s,"s").astype(int))
        train=orig[(orig>=d("2013-01-01"))&(orig<d("2017-01-01")-pad)]
        parts={}
        for tag,O in [("TRAIN",train),("MONITOR",o)]:
            k=dict(n=0,synchronized=0,without00=0,within_4=0,within_8=0,blocked_at_last=0,sync_open_word=0)
            for batch in range(0,len(O),1024):
                tt=O[batch:batch+1024]
                grid=tt[:,None]-lag-step*np.arange(12,-1,-1)
                j=np.minimum(np.searchsorted(t,grid),len(t)-1);p=x[j,3]
                v=(grid==t[j]).all(1)&(p>0).all(1)&np.isfinite(p).all(1)
                b=(p[v,1:]>p[v,:-1]).astype(int)
                u,S=ends(b);sync=u>0
                k["n"]+=int(len(b));k["synchronized"]+=int(sync.sum())
                k["without00"]+=int((sync&((b[:,1:]|b[:,:-1])==1).all(1)).sum())
                k["within_4"]+=int((sync&(u<=4)).sum());k["within_8"]+=int((sync&(u<=8)).sum())
                k["blocked_at_last"]+=int((u==12).sum());k["sync_open_word"]+=int((sync&(S%2==1)).sum())
            parts[tag]=k
        out[name]=dict(parts,reference_sha256=ref)
    return dict(result=out,minute_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
