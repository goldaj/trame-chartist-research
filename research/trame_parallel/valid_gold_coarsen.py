"""Fixed coarse-grid witnesses for PAXG, no training or exported price levels."""
import csv,io,json,sys,zipfile
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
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
    unit=10**8
    groups={}
    for i in np.flatnonzero(upd):
        stamp=int(t[i].astype(int))-3*3600
        a,b=z[stamp-3600],z[stamp]
        assert (a==b)==n[i]
        key=str(np.datetime64(stamp,'s'))[:7]
        rec=groups.setdefault(key,[0,0,0,0,0])
        rec[0]+=1;rec[1]+=a==b
        rec[2]+=a//unit==b//unit
        rec[3]+=(a+unit//2)//unit==(b+unit//2)//unit
        rec[4]+=(a%unit==0 and b%unit==0)
    return dict(columns=['n','raw','floor','nearest_half_up','identical_input_grid_pair'],groups=groups)

if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
