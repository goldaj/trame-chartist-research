"""D1-752: change of dominant term inside fixed cross-quote conflict."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.token_grammar.ethpunct_d1 import gather
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="3bb67fcdec282726a30bc9960d0bfd524285da93"

def pack(b,r,v,early=False):
    sb=np.sign(b); sr=np.sign(r)
    conflict=sb*sr<0
    z=np.round(b+r,12); result=np.sign(z)
    hit=conflict.copy()
    if not early:
        hit[:,0]=False
        hit[:,1:]&=conflict[:,:-1]&(sb[:,1:]==sb[:,:-1])&(result[:,1:]*result[:,:-1]<0)
    k=hit.argmax(1); ix=np.arange(len(k)); mask=hit.any(1)
    pct=np.divide(abs(z),abs(b)+abs(r),out=np.zeros_like(z),where=abs(b)+abs(r)>0)
    a=np.c_[np.ones(len(k)),(k+1)/24,result[ix,k],pct[ix,k],v[ix,k]]
    a[~mask]=0
    return a

def check():
    b=np.array([[.02,.04]]);r=np.array([[-.05,-.03]]);v=np.array([[.7,.3]])
    z=pack(b,r,v)
    assert z[0,1]==2/24 and z[0,2]==1 and z[0,4]==.3
    assert not pack(b,np.array([[-.05,-.06]]),v)[0,0]
    assert not pack(b[:,:1],r[:,:1],v[:,:1])[0,0]
    assert pack(b,r,v,True)[0,1]==1/24
    np.testing.assert_array_equal(z,pack(np.c_[b,[-.1]],np.c_[r,[.2]],np.c_[v,[.1]]))

def minute_votes(mt,mx,o,b):
    ticks=o[:,None]-60*np.arange(1440,-1,-1)
    j=np.minimum(np.searchsorted(mt,ticks),len(mt)-1)
    move=np.sign(np.round(np.diff(np.log(mx[j,3]),axis=1),12)).reshape(-1,24,60)
    exact=(mt[j]==ticks).all(1)&(mx[j,4]>0).any(1)
    return (move*np.sign(b)[:,:,None]==1).mean(2),exact

def run(out):
    check(); root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    tape={};epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(epins)==MONTHS
    for m in MONTHS:
        info,v=load_month(root/"ethphase_sources",m,False)
        assert info["sha256"]==epins[m] and not tape.keys()&v.keys()
        tape.update(v)
    et=np.array(sorted(tape));ep=np.array([tape[k] for k in et])
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60);o=t-tr.DAY-2*tr.H1
    e,ek=gather(et,np.log(ep),o,26); c,ck=gather(ht,np.log(hx[:,3]),o,25)
    b,r,lag=(np.round(np.diff(z,axis=1),12) for z in (c,e[:,1:],e[:,:-1]))
    v,mok=minute_votes(mt,mx,o,b)
    ok=ek&ck&mok
    yr=int(np.datetime64("2021-01-01","s").astype(int))
    train=ok&(t<yr-20*tr.DAY)
    evalm=ok&(t>=yr)
    assert train.sum()>300 and evalm.sum()>300
    main=pack(b,r,v); plain=main.copy();plain[:,4]=0
    features=dict(cross=main,earliest=pack(b,r,v,True),lag=pack(b,lag,v),no_minute=plain)
    pred=dict(base=q.copy()); description={}
    for k,x in features.items():
        valid=x[:,0]>0
        trn=train&valid
        ev=evalm&valid
        pred[k]=q.copy()
        if trn.any() and ev.any():pred[k][ev]=np.clip(q[ev]+.5*fit(x,y,trn,np.flatnonzero(ev)),0,1)
        description[k]=dict(train=int(trn.sum()),monitor=int(ev.sum()),mean_close_h=float(np.mean(x[ev,1])*24) if ev.any() else None)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,eth_pins=epins,h1_sha256=tr.SOURCE,reference_sha256=ref,
      train_n=int(train.sum()),monitor_n=int(evalm.sum()),classification=description,
      pooled=summary(t,y,p,pred),matched=summary(t[evalm],y[evalm],p[evalm],{k:v[evalm] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=evalm,**pred)

if __name__=="__main__":
    run(Path(sys.argv[1]))
