from urllib.request import urlopen
from urllib.error import URLError,HTTPError
from hashlib import sha256
from decimal import Decimal
import csv,io,json
BASE="https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/VX"
EX={'2021-02-17':'G1','2021-03-17':'H1','2021-04-21':'J1'}
D=('2021-02-16','2021-02-17','2021-02-18')
def get(exp):
    assert exp<'2022'
    with urlopen(f'{BASE}/VX_{exp}.csv',timeout=6) as r:
        raw=r.read(150001)
    if len(raw)>150000:raise ValueError("size")
    z=csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
    vals={};ids=set();final=False
    for a in z:
        d=a.get('Trade Date','')
        if not('2000-01-01'<=d<=exp):raise ValueError("date")
        if d not in D:continue
        if d==exp:final=True;continue
        if d in vals:raise ValueError("duplicate")
        ids.add(a.get('Futures',''))
        val=Decimal(a['Settle'])
        if val.is_finite() and val>0:vals[d]=val
    return vals,dict(n=len(vals),seen_expiry_row=final,sha=sha256(raw).hexdigest(),symbols=sorted(ids),columns=z.fieldnames)
def ratios(p,merged):
    for d in D:
        for x in merged:
            if x<=d:continue
            if d in merged[x]:p.setdefault(d,{})[x]=merged[x][d]
    summary=[]
    for a,b in zip(D,D[1:]):
        x,y=p.get(a,{}),p.get(b,{})
        common=sorted(x.keys()&y.keys())
        if len(x)<2 or len(y)<2 or len(common)<2:continue
        aa,ab=sorted(x)[:2];ba,bb=sorted(y)[:2];u,v=common[:2]
        same=(y[v]*x[u])/(y[u]*x[v])-1
        cross=(y[bb]*x[aa])/(y[ba]*x[ab])-1
        summary.append(dict(days=[a,b],common=[u,v],changed_pair=(aa,ab)!=(ba,bb),
            same_ratio_pct=float(100*same),naive_ratio_pct=float(100*cross)))
    return summary
PIN={'2021-02-17':'ed9f4381dead986af6f25f11923c40a1f1997a44f916f417bff36c30df4c8b3c','2021-04-21':'0d707904eafaa6ea39c727a5e843eeb6b692577c63b7ae14835227dd90643029'}
IDENT={'2021-03-17':'H (Mar 2021)','2021-02-17':'G (Feb 2021)','2021-04-21':'J (Apr 2021)'}
if __name__=="__main__":
    meta={};s={}
    for exp in IDENT:
        try:
            s[exp],meta[exp]=get(exp)
            if meta[exp]['symbols']!=[IDENT[exp]] or (exp in PIN and meta[exp]['sha']!=PIN[exp]):
                raise ValueError('identity or pin')
        except HTTPError as e:meta[exp]=dict(state='HTTP '+str(e.code));break
        except (URLError,TimeoutError,KeyError,ValueError) as e:
            meta[exp]=dict(state=type(e).__name__);break
    z=ratios({},s) if all('n' in q for q in meta.values()) and len(meta)==3 else []
    # Publish only counts, never prices, ratios by session or directions.
    def sign(v):return (v>0)-(v<0)
    print(json.dumps(dict(metadata=meta,n=len(z),pair_changed=sum(a['changed_pair'] for a in z),
        sign_difference=sum(sign(a['same_ratio_pct'])!=sign(a['naive_ratio_pct']) for a in z),
        sign_difference_on_changed_pair=sum(a['changed_pair'] and sign(a['same_ratio_pct'])!=sign(a['naive_ratio_pct']) for a in z)),sort_keys=True))
