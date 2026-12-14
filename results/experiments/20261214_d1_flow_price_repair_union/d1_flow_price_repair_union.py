from d1_saturated_walk_quorum import windowing
from h1_bitfinex_first_passage_pilot import gate,passage
from d1_bitfinex_four_window_pilot import vote
from datetime import datetime,timezone
from collections import defaultdict
from pathlib import Path
import numpy as np,sys,json,hashlib

def run(archive):
    ref=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(ref) as d:
        o=d['t'].astype('int64')-86400;p=d['additive']>d['prior'];y=d['y'].astype(bool)
    assert len(o)==1826 and (o%86400==0).all() and o.max()<1640995200
    C,g=gate(Path(archive))
    assert g['admitted'] and g['manifest_sha256']=='97c93a25f1ede5de563e6733ab9403c054a38a2820c5b4386b6714984b47a5e1'
    windows=defaultdict(dict)
    for k,(t,P) in C.items():
        if not k.startswith(('2020','2021')):continue
        windows[k[:8]][int(k[-2:])]=passage(P,(t-300)*1000)
    flux={}
    for d,H in sorted(windows.items()):
        if set(H)!={1,7,13,19}:continue
        day=int(datetime.strptime(d,'%Y%m%d').replace(tzinfo=timezone.utc).timestamp())+86400
        a,b=zip(*H.values());flux[day]=vote(list(a)),vote(list(b))
    price={}
    for year in (2020,2021):
        times,a,b=windowing(Path(f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'),year)
        price.update({int(t):(int(q),int(r)) for t,q,r in zip(times,a,b)})
    fields=np.array([flux.get(int(t),(0,0))+price.get(int(t),(0,0)) for t in o]).T
    wrong=p!=y;w=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[~wrong].sum())
    changes=(fields!=0)&((fields>0)!=p)
    r=changes&wrong;h=changes&~wrong
    a,b=r[:2].any(axis=0),r[2:].any(axis=0)
    parts={}
    for name,m in [('flow_only',a&~b),('price_only',b&~a),('both',a&b),('union',a|b)]:
        parts[name]=dict(n=int(m.sum()),weight=float(w[m].sum()))
    return dict(n=len(o),flow_dates=sum(int(t) in flux for t in o),price_dates=sum(int(t) in price for t in o),
                shared_dates=sum(int(t) in flux and int(t) in price for t in o),base=base,
                flow_arms=['first','terminal'],price_arms=['state','net'],repair=r.sum(axis=1).tolist(),harm=h.sum(axis=1).tolist(),
                parts=parts,perfect_price=base+float(w[b].sum()),perfect_flow=base+float(w[a].sum()),
                perfect_union=base+float(w[a|b].sum()))
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
