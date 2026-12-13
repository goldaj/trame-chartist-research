from hashlib import sha256
import json,sys
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.dualvenueday_d1 import closes
from research.s3r_exotic.binance_full import MONTHS,load_month
def run():
    base=Path('daily39/private_predictions.npz')
    assert sha256(base.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(base,allow_pickle=False) as g:t,y=g['t'],g['y']
    assert len(t)==1826 and t.max()<tr.END
    pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);bh=closes(dict(zip(ht,hx[:,3])));bb={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
        assert not bb.keys()&v.keys();bb.update(v)
    bb=closes(bb);o=t-tr.DAY
    k=np.array([i in bh and j in bh and i in bb and j in bb for i,j in zip(t,o)])
    c,o=t[k],o[k];target=y[k]
    def ep(pool):return np.array([pool[i] for i in c]),np.array([pool[i] for i in o])
    f,g=ep(bh);x,z=ep(bb)
    np.testing.assert_array_equal(f>g,target)
    p=Path(sys.argv[1]);raw=p.read_bytes();arr=json.loads(raw)
    ts=[a[0] for a in arr];start,end=(int(np.datetime64(d,'ms').astype('int64')) for d in ('2018-12-30','2021-12-31'))
    assert ts==sorted(set(ts)) and all(start<=d<end and d%(tr.DAY*1000)==0 for d in ts)
    assert all(len(a)==6 and np.isfinite(a).all() and min(a[1:])>0 and a[4]<=min(a[1:3])<=max(a[1:3])<=a[3] for a in arr)
    fx={a[0]//1000+tr.DAY:a[2] for a in arr}
    sample=Path(sys.argv[2]).read_bytes()
    assert sha256(sample).hexdigest()=="f40c6d785c2391715488e16517505a3e94b65bed8bfe9699cec20c521d688112"
    lookup={a[0]:a for a in arr}
    for a in json.loads(sample):assert lookup[a[0]]==a
    mask=np.array([i in fx and i-tr.DAY in fx and i-2*tr.DAY in fx for i in c])
    q=np.array([[fx[i],fx[i-tr.DAY],fx[i-2*tr.DAY]] for i in c[mask]])
    X,Z=x[mask],z[mask];T=target[mask]
    old=X>Z;curr=X*q[:,0]>Z*q[:,1];lag=X*q[:,1]>Z*q[:,2]
    years=c[mask].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    def report(s):
        return {'n':int(s.sum()),'disagreement_original':int(((old!=T)&s).sum()),'converted':int(((curr!=T)&s).sum()),'lag':int(((lag!=T)&s).sum()),
            'converted_repairs_harms':[int(((old!=T)&(curr==T)&s).sum()),int(((old==T)&(curr!=T)&s).sum())],
            'lag_repairs_harms':[int(((old!=T)&(lag==T)&s).sum()),int(((old==T)&(lag!=T)&s).sum())]}
    print(json.dumps({'audit_rows':len(arr),'expected_calendar_rows':(end-start)//(tr.DAY*1000),'fixture_matched':5,
        'tether_sha256':sha256(raw).hexdigest(),'bitstamp_sha256':tr.SOURCE,
        'common_before_fx':len(c),'original_disagreement_before_fx':int(((x>z)!=target).sum()),
        'calculable':report(np.ones(len(T),bool)),'years':{int(y):report(years==y) for y in np.unique(years)}},indent=2))
if __name__=="__main__":run()