"""Trace WORLDHOUR's PAXG neutral flag to pinned positive-volume candles."""
import csv,io,json,sys,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.goldnumeraire_803_719 import load
from research.trame_parallel.world_failure_budget import PINS

def run(p):
    _,n,_,pin=PINS[0];assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p,allow_pickle=False) as d:
        t=d['t'].astype('datetime64[s]')
        upd=d['PAXGUSDT_mask']==2
        neutral=upd&(d['PAXGUSDT_payload']%3==1)
        prob=d['PAXGUSDT_conditional_mask'][:,2]*d['PAXGUSDT_conditional_word'][:,1::3].sum(1)
    assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
    src=Path('gold803/source');labels,pins,_,_,_=load(src)
    z={}
    for month,h in pins.items():
        assert month<'2022'
        fn='PAXGUSDT-1h-'+month
        raw=(src/(fn+'.zip')).read_bytes()
        assert sha256(raw).hexdigest()==h
        with zipfile.ZipFile(io.BytesIO(raw)) as f:
            for a in csv.reader(io.StringIO(f.read(fn+'.csv').decode('ascii'))):
                stamp=int(a[6])//1000+1
                if stamp not in labels:continue
                o,hi,lo,cl,v=map(float,a[1:6])
                assert cl==labels[stamp] and v>0
                z[stamp]=(o,hi,lo,cl,v)
    u=t.astype(int)-3*3600
    d={}
    for j in np.flatnonzero(upd):
        j=int(j);p0=z[u[j]-3600];p1=z[u[j]]
        raw=p1[3]==p0[3];rounded=(np.round(np.log(p1[3])-np.log(p0[3]),12)==0)
        assert rounded==neutral[j]
        m=str(np.datetime64(int(u[j]),'s'))[:7]
        rec=d.setdefault(m,dict(updates=0,neutral=0,identical_adjacent_closes=0,neutral_with_intrabar_range=0,neutral_with_positive_volume=0,neutral_from_rounding_only=0))
        rec['updates']+=1
        rec['neutral']+=int(rounded)
        rec['identical_adjacent_closes']+=int(raw)
        rec['neutral_with_intrabar_range']+=int(rounded and p1[1]>p1[2])
        rec['neutral_with_positive_volume']+=int(rounded and p1[4]>0)
        rec['neutral_from_rounding_only']+=int(rounded and not raw)
    test=t>=np.datetime64('2021-07-01')
    m=float(prob[test].mean());q=float(neutral[test].mean())
    return dict(by_target_candle_month=d,test=int(test.sum()),test_neutral=int(neutral[test].sum()),
                all_updates=int(upd.sum()),all_neutral=int(neutral.sum()),pooled_unconditional_binary_odds_lower_bound=q*(1-m)/(m*(1-q)))

if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
