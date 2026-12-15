from pathlib import Path
from datetime import datetime,timezone
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from urllib.error import URLError,HTTPError
import sys
src=Path(sys.argv[3]).read_text()
assert '\ndef sign(' in src
exec(compile(src.split('\ndef sign(',1)[0],sys.argv[3],'exec'))
out=Path(sys.argv[4]);out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);T=j['t'];O=T-H
assert len(T)==43800 and max(T)<END and np.all(O%H==0)
a={};b={}
for y in (2020,2021):
    a.update(load_bs(y));b.update(load_bn(y)[0])
I=[k for k,t in enumerate(T) if O[k] in a and t in a and O[k] in b and t in b]
def rr(q,base,n):return np.log(q[int(n)][1]/q[int(base)][1])
Z=[(abs(rr(a,O[k],T[k])),k) for k in I if (rr(a,O[k],T[k])>0)!=(rr(b,O[k],T[k])>0)]
_,i=max(Z,key=lambda z:(z[0],-z[1]))
s,t=int(O[i]),int(T[i])
assert bool(j['y'][i])==(rr(a,s,t)>0) and t+5*H<END
mt={}
yrs={datetime.fromtimestamp(z,timezone.utc).year for z in (s-6*60,t+5*60)}
for yr in yrs:
    p=root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(p.read_bytes()).hexdigest()==PINS[yr]
    d=pd.read_csv(p,usecols=['datetime_utc','close'])
    keys=pd.to_datetime(d.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')+60
    bounds=(keys>=s-6*60)&(keys<=t+5*60)
    mt.update(zip(keys[bounds],d.close.to_numpy()[bounds]))
def sign(x):return int(x>0)-int(x<0)
assert mt[s]==a[s][1] and mt[t]==a[t][1]
bitstamp={k:sign(np.log(mt[t+k*60]/mt[s+k*60])) if t+k*60 in mt and s+k*60 in mt else None for k in (-5,-1,0,1,5)}
def dl(u,n):
    req=Request(u,headers={'User-Agent':'TRAME-historical-audit/1'})
    with urlopen(req,timeout=8) as v:
        raw=v.read(n+1);assert len(raw)<=n
        return raw
def err(e):return {'http':e.code} if isinstance(e,HTTPError) else {'error':type(getattr(e,'reason',e)).__name__}
base='https://data.binance.vision/data/spot/daily/klines/BTCUSDT/1m/'
m1={};hashes=[];fetch=[]
from concurrent.futures import ThreadPoolExecutor
def bin_day(d):
    k=f'BTCUSDT-1m-{d}.zip';f=out/k;g=out/(k+'.CHECKSUM')
    if not (f.exists() and g.exists()):
        p=dl(base+k+'.CHECKSUM',5000)
        raw=dl(base+k,500000)
        assert hashlib.sha256(raw).hexdigest()==p.decode().split()[0]
        f.write_bytes(raw);g.write_bytes(p)
    raw=f.read_bytes();sha=g.read_text().split()[0]
    assert hashlib.sha256(raw).hexdigest()==sha
    close={}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=[s for s in z.namelist() if s.endswith('.csv')];assert len(names)==1
        for q in csv.reader(io.StringIO(z.read(names[0]).decode())):
            if q[0].lower() in ('open_time','opentime'):continue
            u,v=int(q[0]),int(q[6])
            if u%60000 or v!=u+59999:continue
            key=(v+1)//1000
            assert key not in close
            close[key]=float(q[4])
    return close,sha
def coin_read(b):
    x=json.loads(b);assert isinstance(x,list)
    ys={}
    for q in x:
        u,lo,hi,op,cl,vol=q
        if not s-3*H<=u+H<=t+2*H:continue
        assert u%H==0 and 0<lo<=min(op,cl)<=max(op,cl)<=hi and vol>0 and u+H not in ys
        ys[u+H]=cl
    return ys
def get_coin():
    for src in [root/'crossvenue01',root/'crossvenue03']:
        for p in src.glob('coinbase_20*.json'):
            if not ('2020' in p.name or '2021' in p.name):continue
            raw=p.read_bytes()
            try:c=coin_read(raw)
            except (TypeError,ValueError,AssertionError):continue
            if s in c and t in c:return dict(source='cache',sha256=hashlib.sha256(raw).hexdigest(),sign=sign(c[t]-c[s]))
    p=out/'independent.json'
    if not p.exists():
        def iso(x):return datetime.fromtimestamp(x,timezone.utc).isoformat()
        raw=dl('https://api.exchange.coinbase.com/products/BTC-USD/candles?'+urlencode(dict(start=iso(s-2*H),end=iso(t+H),granularity=H)),50000)
        p.write_bytes(raw)
    raw=p.read_bytes(); c=coin_read(raw)
    return dict(source='public_api',sha256=hashlib.sha256(raw).hexdigest(),sign=sign(c[t]-c[s]) if s in c and t in c else None)
ds={datetime.fromtimestamp(k-60,timezone.utc).date().isoformat() for k in (s,t)}
with ThreadPoolExecutor(max_workers=3) as ex:
    bins=[ex.submit(bin_day,d) for d in sorted(ds)]
    coin=ex.submit(get_coin)
    for f in bins:
        try:m,h=f.result(); m1.update(m);hashes.append(h)
        except (URLError,TimeoutError) as e:fetch.append(err(e))
    try: witness=coin.result()
    except (URLError,TimeoutError) as e:witness=err(e)
values={k:bool(k in m1) for k in (s,t)}
same=all(abs(m1[k]/b[k][1]-1)<1e-12 for k in (s,t)) if all(values.values()) else None
print(json.dumps(dict(bitstamp_sign=bitstamp,binance_h1_sign=sign(rr(b,s,t)),binance_m1_available_count=sum(values.values()),
    binance_m1_sign=sign(m1[t]-m1[s]) if all(values.values()) else None,binance_exact_same_closes=same,binance_daily_sha256=hashes,
    fetch=fetch,independent_coinbase=witness),indent=2))
