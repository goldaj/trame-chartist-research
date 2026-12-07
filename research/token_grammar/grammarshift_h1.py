"""Closed token history chooses the next causal boundary rule."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import join, bits

PROTOCOL="8176468cc7a8c421f68ef8590c66344ddb2bcff4"

def route(kind,history,n):
    if kind=="feedback": return int(len(history)==2 and history[0]==history[1] and history[0]!=0)
    if kind=="alternate": return n%2
    if kind=="rupture": return 1
    if kind=="repetition": return 0
    return -1

def scan(t,r,v,kind):
    ends=[]; words=[]; runs=[]; runid=np.zeros(len(t),int); trace=[]
    start=base=seq=nclosed=0
    h=[]
    mode=route(kind,h,nclosed)
    cs=np.r_[0,np.cumsum(v)]
    for i in range(len(t)):
        if i and t[i]-t[i-1]!=tr.H1:
            start=base=i
            seq+=1
            nclosed=0
            h=[]
            mode=route(kind,h,nclosed)
        runid[i]=seq
        n=i-start+1
        if mode<0:
            stop=n==3
        else:
            p=r[i]*r[i-1] if n>=2 else 0
            stop=n==4 or (n>=2 and (p<0 if mode==1 else p>0))
        if not stop: continue
        a=r[start:i+1]
        net=a.sum()
        denom=max(np.abs(a).sum(),1e-14)
        path=np.r_[0,np.cumsum(a)]
        lo=max(base,i-23)
        b=(cs[i+1]-cs[lo])/(i-lo+1)
        w=(cs[i+1]-cs[start])/n
        token=(np.sign(net),n/4,net/denom,np.ptp(path)/denom,(a>0).mean(),w/max(w+b,1e-14))
        ends.append(t[i]);words.append(token);runs.append(seq);trace.append(mode)
        h=(h+[token[0]])[-2:]; nclosed+=1
        mode=route(kind,h,nclosed)
        start=i+1
    return (np.asarray(ends),np.asarray(words).reshape(-1,6),np.asarray(runs),runid),trace

def check():
    assert route("feedback",[1,1],2)==1 and route("feedback",[1,-1],2)==0
    assert route("alternate",[1,1],2)==route("alternate",[1,-1],2)
    t=np.arange(80)*tr.H1
    t[51:]+=tr.H1
    r=np.r_[.03,.03,.03,.03,.03,-.01,np.resize([.03,-.01,-.02,.04,.05,-.08],74)]
    v=1+np.arange(len(t),dtype=float)
    for k in ("feedback","alternate","repetition","rupture","fixed"):
        pre,m=scan(t[:60],r[:60],v[:60],k)
        new=r.copy(); new[60:]*=-30
        whole,trace=scan(t,new,v,k)
        n=len(pre[0])
        for a,b in zip(pre[:3],whole[:3]): np.testing.assert_array_equal(a,b[:n])
        assert m==trace[:n]
        assert not join(t,whole,t[[51]])[-1].any()
        assert join(t,whole,t[[77]])[-1].all()
        if k=="feedback": assert m[:3]==[0,0,1] and np.all(pre[1][:3,1]==.5)

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    raw=np.round(np.log(hx[:,3]/hx[:,0]),12)
    modes={}; masks=[]; geometry={}
    for k in ("feedback","alternate","repetition","rupture","fixed"):
        stream,trace=scan(ht,raw,hx[:,4],k)
        w,age,ok=join(ht,stream,t-tr.H1)
        masks.append(ok)
        geom=w[:,:,1]*4
        in_period=(stream[0]>=t.min()-tr.H1)&(stream[0]<=t.max()-tr.H1)
        geometry[k]=dict(last_duration_counts=np.bincount(geom[ok,-1].astype(int),minlength=5)[2:5].tolist(),
                         mean_covered_hours=float(geom[ok].sum(1).mean()),
                         emitted_mode_counts=dict(Counter(np.asarray(trace)[in_period].tolist())),
                         mean_open_age_hours=float(age[ok].mean()))
        modes["cross" if k=="feedback" else k]=np.c_[w.reshape(len(t),-1),age/4]
    ok=np.logical_and.reduce(masks)
    pred={key:q.copy() for key in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                geometry=geometry,repairs_damages=repair,logscore_bits={key:bits(y,v) for key,v in pred.items()},
                disagreements_vs_feedback={key:int(((v>p)!=(pred["cross"]>p)).sum()) for key,v in pred.items()},
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
