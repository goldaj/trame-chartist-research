"""Price-grid audit on pinned PAXG candles, no price levels emitted."""
import csv,io,json,sys,zipfile
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from math import gcd
import numpy as np
from research.token_grammar.goldnumeraire_803_719 import load
from research.trame_parallel.world_failure_budget import PINS

def run(path):
    assert sha256(path.read_bytes()).hexdigest()==PINS[0][3]
    with np.load(path,allow_pickle=False) as d:
        t=d['t'].astype('datetime64[s]')
        upd=d['PAXGUSDT_mask']==2
        n=upd&(d['PAXGUSDT_payload']%3==1)
    assert t.max()<np.datetime64('2022-01-01')
    src=Path('gold803/source');labels,pins,_,_,_=load(src)
    z={}
    for month,h in pins.items():
        assert month<'2022'
        fn='PAXGUSDT-1h-'+month
        raw=(src/(fn+'.zip')).read_bytes();assert sha256(raw).hexdigest()==h
        with zipfile.ZipFile(io.BytesIO(raw)) as f:
            for a in csv.reader(io.StringIO(f.read(fn+'.csv').decode('ascii'))):
                stamp=int(a[6])//1000+1
                if stamp not in labels:continue
                q=Decimal(a[4])*10**8
                assert q==int(q)
                z[stamp]=int(q)
    steps=[10**i for i in (4,5,6,7,8)]
    def blank():
        return dict(total=0,neutral=0,close_on_grid=[0 for _ in steps],delta_on_grid_nonzero=[0 for _ in steps],delta_gcd_units=0)
    months={};days={}
    for i in np.flatnonzero(upd):
        stamp=int(t[i].astype(int))-3*3600
        q=z[stamp];d=q-z[stamp-3600]
        assert (d==0)==n[i]
        key=str(np.datetime64(stamp,'s'))
        for m in (months.setdefault(key[:7],blank()),days.setdefault(key[:10],blank())):
            m['total']+=1;m['neutral']+=int(d==0)
            for k,scale in enumerate(steps):
                m['close_on_grid'][k]+=int(q%scale==0)
                m['delta_on_grid_nonzero'][k]+=int(d!=0 and d%scale==0)
            m['delta_gcd_units']=gcd(m['delta_gcd_units'],abs(d))
    periods={}
    for j,k in enumerate(steps):
        active=[(key,v['delta_on_grid_nonzero'][j]/(v['total']-v['neutral'])) for key,v in days.items() if v['total']-v['neutral']>=12]
        hit=[(key,weight) for key,weight in active if weight>=.90]
        new=[key for k,(key,_) in enumerate(active) if k+7<=len(active) and min(v for _,v in active[k:k+7])>=.90]
        periods[str(k)]=dict(days_90pct=len(hit),first_90pct=hit[0][0] if hit else None,first_persistent_week=new[0] if new else None)
    return dict(months=months,steps_fixed_point_units=steps,persistence=periods,source_sha256=PINS[0][3])

if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
