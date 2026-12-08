"""D1-449: fixed-age first-witness role for resolved daily cases."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="48f20dcd1b0fc0bbb76f8f2bd7da8fe16c83581b"
from research.token_grammar.daywitness_d1 import read as candles,pack,DAY,HOUR
from research.token_grammar.orderwitness_h1 import direction,scan
def feature_start(t):return t-3*DAY
SGN={"up":1,"down":-1,"none":0,"ambiguous":0}
def token(ts,d,h):
    cur,old=d.get(ts),d.get(ts-DAY)
    if cur is None or old is None or old[1]<=old[2] or old[4]<=0 or cur[4]<=0:return None
    status,hrs=pack(cur,h,ts)
    if status!="complete":return None
    o,hi,lo,c,v=map(float,cur);radius=(old[1]-old[2])/2
    a,b=old[3]-radius,old[3]+radius
    coarse=direction(cur,a,b)
    m=[(c-o)/max(hi-lo,1e-14),np.tanh(float((cur[1]-cur[2])/(2*radius))),SGN[coarse],float(coarse=="ambiguous")]
    fine,age=scan(hrs,a,b)
    mask=int(coarse=="ambiguous" and SGN[fine]!=0)
    if mask:
        close,_=scan(hrs,a,b,True)
        return m+[1,(age+1)/24,SGN[fine],SGN[close],1 if ts//DAY%2 else -1]
    return m+[0,0,0,0,0]
def check():
    assert feature_start(100*DAY)+DAY==98*DAY and 99*DAY-(feature_start(100*DAY)+DAY)==DAY
    old=(100,104,96,100,1);cur=(100,103,99,102,24)
    h={k:(100,103,99,102,1) for k in range(0,DAY,HOUR)}
    v=token(0,{0:cur,-DAY:old},h)
    assert v[-5:]==[0,0,0,0,0]
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    hx,hpin=candles("H1",HOUR);d,dpin=candles("D1",DAY)
    raw=[token(int(feature_start(x)),d,hx) for x in t];ok=np.array([r is not None for r in raw])
    z=np.array([r if r is not None else [0]*9 for r in raw])
    obs=dict(cross=z[:,:7],close=np.c_[z[:,:6],z[:,7]],parity=np.c_[z[:,:6],z[:,8]],mask=z[:,:6],margins=z[:,:4])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      daily_sha256=dpin,resolved_adjusted=int(z[adj,4].sum()),
      decisions_vs_mask=int(((pred["cross"]>p)!=(pred["mask"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
