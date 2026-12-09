"""D1-716: transfer rhythm from petroleum spot quotations without using live oil."""
import csv,json,io
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethteacher_h1_798 import model
from research.token_grammar.eurhour_h1_796 import epoch
from research.token_grammar.wickchoir import read,summary,bars
PROTOCOL="87fbd032cf919c6946e408ce942909d62fc93319"
PINS={
 "brent_sources/DCOILBRENTEU-20150101-20211224.csv":"c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de",
 "wti_sources/DCOILWTICO-20150101-20211224.csv":"74c9eb267f33dedbbf86b5fb126b2203369414ffc077ce3a5a7344fb6edb3dfc"}
STOP=epoch("2019-12-01")
def file(path,sha):
    b=Path(path).read_bytes();assert sha256(b).hexdigest()==sha
    d={}
    for ts,s in list(csv.reader(io.StringIO(b.decode("ascii"))))[1:]:
        t=epoch(ts)
        if t>=STOP or s in ("","."):continue
        n=float(s);assert np.isfinite(n) and n>0 and t not in d
        d[t]=n
    return d
def feats(pr):
    r=np.round(np.diff(np.log(pr),axis=1),12)
    den=abs(r).mean(1,keepdims=True)
    s=np.divide(r,den,out=np.zeros_like(r),where=den>1e-14).reshape(-1,4,4)
    return np.c_[s.mean(2),abs(s).mean(2)]
def check():
    a=np.exp(np.arange(17)[None,:]*.02)
    np.testing.assert_allclose(feats(a),feats(a*5),atol=1e-12)
    np.testing.assert_allclose(feats(1/a),np.c_[-feats(a)[:,:4],feats(a)[:,4:]],atol=1e-12)
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);day,v=bars(ht,hx,tr.DAY,tr.H1);btc=dict(zip(day,v[:,3]))
    po,px=[file(p,h) for p,h in PINS.items()]
    sessions=np.array(sorted(po.keys()&px.keys()))
    raw=[];refil=[];target=[];ds=[];ids=[]
    for i,close in enumerate(t):
        if close<epoch("2017-01-01") or close>=STOP:continue
        if not (close in po and close in px and close-tr.DAY in po and close-tr.DAY in px):continue
        idx=np.searchsorted(sessions,close-2*tr.DAY,side="right")
        if idx<17:continue
        g=sessions[idx-17:idx]
        assert g[-1]<=close-2*tr.DAY
        if not all(j in btc for j in g):continue
        rg=close-tr.DAY*np.arange(18,1,-1)
        if not all(j in btc for j in rg):continue
        raw.append(([po[j] for j in g],[px[j] for j in g]))
        refil.append(([btc[j] for j in rg],[btc[j] for j in g]))
        target.append((po[close]>po[close-tr.DAY],px[close]>px[close-tr.DAY],y[i]))
        ds.append(g);ids.append(i)
    p0,p1=np.array(raw).transpose(1,0,2);b0,b1=np.array(refil).transpose(1,0,2);z0,z1,yt=np.array(target).T
    e0=epoch("2020-01-01");ev=t>=e0
    assert len(ids)>=90 and e0-t[ids[-1]]>=31*tr.DAY and ev.sum()==731
    g=t[ev,None]-tr.DAY*np.arange(18,1,-1);assert all(k in btc for k in g.ravel())
    x=feats(np.array([[btc[k] for k in row] for row in g]))
    rp=model(feats(p0),z0,x);rw=model(feats(p1),z1,x)
    rb=model(feats(b0),yt,x);rc=model(feats(b1),yt,x)
    rs=model(feats(p0),np.roll(z0,47),x)
    pred={k:q.copy() for k in ("base","cross","wti","oil_blend","btc","btc_clock","shift")}
    for k,z in dict(cross=rp,wti=rw,oil_blend=.5*(rp+rw),btc=rb,btc_clock=rc,shift=rs).items():
        pred[k][ev]=np.clip(q[ev]+.5*z,0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,train=len(ids),adjustable=int(ev.sum()),oil_pins=PINS,
      median_oil_calendar_span_days=float(np.median((np.array(ds)[:,-1]-np.array(ds)[:,0])/tr.DAY)),
      train_native_direction_agreement={k:float((v==yt).mean()) for k,v in (("brent",z0),("wti",z1))},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=ev,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
