"""Quantify minute presence, trading activity, and verified idle states."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
KEYS={'H1':('revmirror_h1_1041_v2','1d886fdd3fd8e799d3f357173c7117285c805cbe0373a648b82054a617e1954c',43800,3*tr.H1),
      'D1':('revmirror_d1_941','7b8b7266752260a24714886648d15ef10ff19dcce1208c1b255dfaa2189a3690',1826,2*tr.DAY)}
def run():
    f=Path('input');tr.validate_minute_sources(f,Path('input-manifest.json'))
    assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read('M1',f,60);ht,_=read('H1',f,tr.H1)
    assert mt.max()<=tr.END and ht.max()<=tr.END
    date=lambda s:int(np.datetime64(s,'s').astype(int))
    def audit(t,lag):
        y=(t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970)
        g=(t-lag)[:,None]-60*np.arange(17,-1,-1)
        j=np.minimum(np.searchsorted(mt,g),len(mt)-1)
        o,h,l,c,v=[mx[j,k] for k in range(5)]
        present=(mt[j]==g).all(1)&np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
        ok=present&(v>=0).all(1)&(l>0).all(1)
        idle=(v==0)&ok[:,None]
        flat=(o==h)&(h==l)&(l==c)
        a=(v>0)&ok[:,None];p=a&(c>o);m=a&(c<o)
        report={}
        for yr in np.unique(y):
            z=y==yr
            report[str(yr)]=dict(n=int(z.sum()),known=int((ok&z).sum()),all_active=int(((a.sum(1)==18)&z).sum()),
                     at_least_6_executed=int(((a.sum(1)>=6)&z).sum()),both_voices_twice=int(((p.sum(1)>=2)&(m.sum(1)>=2)&z).sum()),
                     idle_minutes=int(idle[z].sum()),nonflat_idle=int((idle&~flat)[z].sum()),
                     idle_changed_close=int((idle[:,1:]&(c[:,1:]!=c[:,:-1]))[z].sum()))
        return report
    out={}
    for hz,(d,pin,n,lag) in KEYS.items():
        path=Path('experiments-local',d,'a','private_predictions.npz')
        assert sha256(path.read_bytes()).hexdigest()==pin
        with np.load(path,allow_pickle=False) as z:t=z['t']
        assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<tr.END
        dt=1 if hz=='H1' else tr.DAY
        starts=ht[(ht>=date('2012-01-01'))&(ht<date('2017-01-01')-20*(tr.H1 if hz=='H1' else tr.DAY))&(ht%dt==0)]
        out[hz]=dict(train=audit(starts,lag),monitor=audit(t,lag))
    return out
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
