"""D1-802: calibrate a causal router on predictions from earlier frozen heads."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, forbiddenphrase_d1_797 as af, parikhreturn_d1_799 as bp
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f534a81805a654028708202503f8d2895521d356"

def states(a,b):
    both=(a[:,0]>0)&(b[:,0]>0)
    d=np.rint((a[:,1]-b[:,1])*360)
    return np.where(both,np.where(d<=-60,1,np.where(d>=60,2,0)),-1)

def choose(select,u,v,y,ps):
    n=int(select.sum())
    if not n:return dict(n=0,choice=0,loss=None)
    w=(u+v)*.5
    losses=np.array([np.mean((np.clip(ps[select]+z[select],0,1)-y[select])**2) for z in (w,u,v)])
    winner=int(np.argmin(losses))
    if n<40 or losses[0]-losses[winner]<.0001:winner=0
    return dict(n=n,choice=winner,loss=losses.tolist())

def check():
    a=np.array([[1,1/6],[1,1/2],[0,0],[1,1/3]])
    b=np.array([[1,1/3],[1,1/3],[1,1/2],[1,1/3]])
    np.testing.assert_array_equal(states(a,b),[1,2,-1,0])
    x=np.arange(80)>39
    u=.1*(2*x.astype(int)-1);p=np.full(80,.5)
    assert choose(np.ones(80,bool),u,-u,x,p)["choice"]==1
    assert choose(x&(np.arange(80)>50),u,-u,x,p)["choice"]==0

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    aa,v=af.forms(mt,mx,end);bb,w=bp.forms(mt,mx,end)
    a=aa["full"];b=bb["full"];good=oo&v&w
    split=stamp("2015-01-01");expiry=stamp("2017-01-01")-20*tr.DAY
    train=(ts<split-20*tr.DAY)&good
    calibration=(ts>=split)&(ts<expiry)&good
    assert ts[train].max()<end[calibration].min() and ts[calibration].max()<end[ii].min()
    ca=good&(a[:,0]>0);cb=good&(b[:,0]>0)
    delta=[]
    for desc,h in ((a,ca),(b,cb)):
        use=train&h
        assert use.sum()>=40
        d=np.zeros(len(ts));d[h]=.5*fit(desc,yy,use,np.flatnonzero(h))
        delta.append(d)
    u,v=delta
    st=np.where(good,states(a,b),-1)
    both=st>=0
    s0=np.full(len(ts),yy[train].mean())
    gate={str(k):choose(calibration&(st==k),u,v,yy,s0) for k in range(3)}
    static=choose(calibration&both,u,v,yy,s0)
    selections=np.array([gate[str(k)]["choice"] for k in range(3)])
    lag=np.r_[-1,np.where(np.diff(ts)==tr.DAY,st[:-1],-1)]
    single=np.where(ca,u,np.where(cb,v,0.))
    avg=np.where(both,(u+v)*.5,single)
    choose_from=lambda a: np.where(a==1,u,np.where(a==2,v,avg))
    apply=lambda z: np.clip(q+z[ii],0,1)
    pp=dict(base=q.copy(),avg=apply(avg),static=apply(np.where(both,choose_from(static["choice"]),avg)),
            cross=apply(np.where(both,choose_from(selections[np.maximum(st,0)]),avg)),
            lag=apply(np.where(both&(lag>=0),choose_from(selections[np.maximum(lag,0)]),avg)),
            A=apply(u),B=apply(v))
    repairs={}
    for k,val in pp.items():
        repairs[k]={}
        for c in ("base","avg"):
            ok=(pp[c]>p)==y;now=(val>p)==y
            repairs[k][c]=[int(np.sum(~ok&now)),int(np.sum(ok&~now))]
    ix=both[ii]
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),reference_sha256=base,
      minute_pins=pins,h1_sha256=tr.SOURCE,n_train=int(train.sum()),train_closed=[int((train&ca).sum()),int((train&cb).sum())],
      n_calibration=int(calibration.sum()),n_both=int(ix.sum()),calibration_gate=gate,static_gate=static,
      eval_state_counts={str(k):int((st[ii]==k).sum()) for k in (-1,0,1,2)},repair_harm=repairs,
      pooled=summary(t,y,p,pp),both=summary(t[ix],y[ix],p[ix],{k:v[ix] for k,v in pp.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=good[ii],state=st[ii],**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
