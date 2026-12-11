"""Placebo dates seven days after the 24 frozen releases in 2020–2021."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from datetime import date,timedelta
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.minutelength_h1_814 import gather
ROOT=Path('.')
P=Path('experiments-local/world_dpr_permian_2020_21_replay/panel.json')
PIN="d4fcecc1736fabe919f7e9186f2165da1728749cab6a9fc3fc7854411f7dd644"
def stamp(x):return int(np.datetime64(x.rstrip('Z'),'s').astype(int))
assert sha256(P.read_bytes()).hexdigest()==PIN
w=json.loads(P.read_text())['panel']
mode='corrected'; shift=int(sys.argv[1]); assert shift in (0,7)
july=next(e for e in w if e['id']=='2015_07')
assert july['release']=='2015-07-12'
if mode!='original':
    p=date(2015,7,13)
    july['raw_release']=july['release']
    july['release']=p.isoformat()
    july['h1']=(p+timedelta(days=1)).isoformat()+'T06:00:00Z'
    july['d1']=(p+timedelta(days=2)).isoformat()+'T00:00:00Z'
assert len(w)==84 and w[0]['id']=='2015_01' and w[47]['id']=='2018_12' and w[59]['id']=='2019_12' and w[-1]['id']=='2021_12'
assert sha256(tr.files(ROOT/'input','H1')[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",ROOT/"input",tr.H1)
ed=[(e,p) for e,p in zip(w[1:],w) if p['revision'] is not None and e['revision'] is not None]
rev=np.array([e['revision'] for e,p in ed])
hist=np.array([p['revision'] for e,p in ed])
dt=np.array([stamp(e['release']) for e,p in ed]);prev=np.array([stamp(p['release']) for e,p in ed])
clock=np.c_[np.array([date.fromisoformat(e['release']).weekday()!=0 for e,p in ed],float),(dt-prev)/(35*tr.DAY)]
phase=np.array([e['projected_sign'] for e,p in ed])
def run(name,step,offset,record,basekey,setup):
    t0=np.array([stamp(e[name])+step*offset for e,_ in ed])
    trn=(t0<stamp('2017-01-01')-20*step);ev=t0>=stamp('2020-01-01')
    ix=next(i for i,(e,_) in enumerate(ed) if e['id']=='2015_07')
    if mode=='drop':trn[ix]=False
    assert trn.sum()==(22 if name=='h1' else 21) and ev.sum()==24
    gates=np.array([stamp(e[name])+step*offset for e in w])
    if shift:t0[ev]+=shift*tr.DAY
    mingap=int(np.min(np.abs(t0[ev,None]-gates[None,:])))
    if shift:assert mingap>=6*tr.DAY
    assert t0.max()<stamp('2022-01-01')
    histy,ok=gather(ht,np.log(hx[:,3]),t0,step,1);y=histy[:,-1]>histy[:,0];assert ok.all()
    dat,pin=record(ROOT,setup);tt,yy,p,q=[dat[k] for k in ('t','y','prior',basekey)]
    assert tt.max()<tr.END
    j=np.searchsorted(tt,t0[ev]);assert np.array_equal(tt[j],t0[ev]) and np.array_equal(yy[j],y[ev])
    base=q[j];prior=p[j];yy0=y[ev]
    def delta(z):
        u=z[trn];v=z[ev];mu=u.mean(0);sd=np.maximum(u.std(0),.5)
        u=(u-mu)/sd;v=(v-mu)/sd
        f=np.linalg.solve((u.T@u)/len(u)+np.eye(u.shape[1]),u.T@(y[trn]-.5)/len(u))
        return .25*(v@f)
    arms=dict(clock=clock,cross=np.c_[clock,np.sign(rev)],magnitude=np.c_[clock,np.clip(rev/50,-2,2)],lag=np.c_[clock,np.sign(hist)],projection=np.c_[clock,phase])
    pred={k:np.clip(base+delta(a),0,1) for k,a in arms.items()};pred['base']=base
    b=(base>prior)==yy0
    def score(p):
        ak=(p>prior)==yy0;assert yy0.any() and (~yy0).any()
        return dict(ba=float((ak[yy0].mean()+ak[~yy0].mean())/2),brier=float(np.mean((p-yy0)**2)),repair=int((ak&~b).sum()),errors=int((~ak&b).sum()))
    draw=np.random.default_rng(746).integers(len(yy0),size=(12000,len(yy0)));ys=yy0[draw]
    good=ys.any(1)&(~ys).any(1);draw=draw[good];ys=ys[good]
    def interval(a,b):
        v=((pred[a]>prior)==yy0).astype(int)-((pred[b]>prior)==yy0).astype(int);v=v[draw]
        q=.5*((v*ys).sum(1)/ys.sum(1)+(v*~ys).sum(1)/(~ys).sum(1))
        return np.quantile(q,[.025,.975]).tolist()
    yyyy=t0[ev].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    by={}
    for yr in (2020,2021):
        sel=yyyy==yr
        assert sel.sum()==12
        vals={}
        for k,r in pred.items():
            yy1=yy0[sel];hit=((r>prior)==yy0)[sel]
            vals[k]=float(.5*(hit[yy1].mean()+hit[~yy1].mean())) if yy1.any() and (~yy1).any() else None
        by[str(yr)]=vals
    return dict(by_year=by,min_gap_seconds=mingap,train=int(trn.sum()),monitor=int(ev.sum()),up=int(yy0.sum()),scores={k:score(v) for k,v in pred.items()},
                july_train=bool(trn[ix]),july_origin=int(t0[ix]),clock_july=clock[ix].tolist(),clock_august=clock[ix+1].tolist(),contrast={k:interval("cross",k) for k in ("base","clock","lag")},reference_sha256=pin)
print(json.dumps(dict(shift=shift,H1=run('h1',tr.H1,3,tr.hourly,'cut',54),D1=run('d1',tr.DAY,2,tr.daily_record,'additive',38),panel=PIN),indent=2,sort_keys=True))




