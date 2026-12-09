"""H1-859: two algorithms selected on disjoint prior TRAIN only."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, tripareto_h1_855 as p, doublemandate_h1_857 as d
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="5ddffdd5fc0fc9b4c34d493cd7f799538a8c6c6e"

def chooser(state,scores,y,prior):
    loss=(np.clip(prior+.5*scores,0,1)-y[:,None])**2
    both=[loss.mean(0),loss[~state].mean(0),loss[state].mean(0)]
    index=[int(l[1]+1e-12<l[0]) for l in both]
    return index,both

def check():
    state=np.array([True,False,True,False]);y=np.array([1.,0.,1.,0.])
    z=np.array([[.4,-.4],[.4,-.4],[.4,-.4],[.4,-.4]])
    q,_=chooser(state,z,y,.5)
    assert q==[0,1,0]
    p.check();d.check()

def correction(x,y,train,sel):
    hit=x[:,0]>0
    if not (train&hit).any():return np.zeros(len(sel))
    if not hit[sel].any():return np.zeros(len(sel))
    z=np.zeros(len(sel));live=hit[sel]
    z[live]=fit(x,y,train&hit,sel[live])
    return z

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,prior,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    z,zok=p.make(mt,mx,end);a,aok=d.make(mt,mx,end)
    mat=[z["full"],a["full"]]
    grid=end[:,None]-60*np.arange(59,29,-1)
    j=np.minimum(np.searchsorted(mt,grid),len(mt)-1)
    v=mx[j]
    body=np.sign(np.round(np.log(v[:,:,3]/v[:,:,0]),12))
    net=np.sign(np.round(np.log(v[:,-1,3]/v[:,0,0]),12))
    state=net*body.sum(1)>0
    ok=oo&zok&aok&(mt[j]==grid).all(1)
    b2015=stamp("2015-01-01");b2017=stamp("2017-01-01")
    a=ok&(ts<b2015-20*tr.H1)
    vs=ok&(ts>=b2015)&(ts<b2017-20*tr.H1)
    full=ok&(ts<b2017-20*tr.H1)
    ri=np.flatnonzero(vs)
    zz=np.stack([correction(x,yy,a,ri) for x in mat],axis=1)
    idx,loss=chooser(state[ri],zz,yy[ri],yy[a].mean())
    adj=ok[ii];ca=ii[adj]
    u=np.stack([correction(x,yy,full,ca) for x in mat],axis=1)
    aa=np.arange(len(ca))
    chosen=np.where(state[ca],idx[2],idx[1])
    arms={"cross":u[aa,chosen],"best_static":u[:,idx[0]],
          "tripareto":u[:,0],"doublemandate":u[:,1],"mean":u.mean(1),"calendar":u[aa,(t[adj]//tr.H1)%2]}
    pp={"base":q.copy()}
    for key,w in arms.items():
        pp[key]=q.copy();pp[key][adj]=np.clip(q[adj]+.5*w,0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,grammar_sha256={v.__name__:sha256(Path(v.__file__).read_bytes()).hexdigest() for v in (p,d)},
      h1_sha256=tr.SOURCE,reference_sha256=base,n_fit=int(a.sum()),n_gate=int(vs.sum()),
      n_gate_states=np.bincount(state[ri],minlength=2).tolist(),selection=idx,
      gate_briers=[x.tolist() for x in loss],coverage=int(adj.sum()),
      branch_counts=np.bincount(chosen,minlength=2).tolist(),
      closed_counts=[int((x[ca,0]>0).sum()) for x in mat],
      selected_closed=int((np.stack([x[ca,0]>0 for x in mat],axis=1)[aa,chosen]).sum()),
      matched=summary(t[adj],y[adj],prior[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,prior,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=prior,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
