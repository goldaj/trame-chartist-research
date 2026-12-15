from pathlib import Path
import sys
src=Path(sys.argv[4]).read_text()
assert '\nassert hashlib.sha256(pred.read_bytes())' in src
exec(compile(src.split('\nassert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[4],'exec'))
from decimal import Decimal
from collections import Counter
STEP=8*3600*1000
START=1577836800000;STOP=1640995200000
def read_market(folder,symbol):
    data={};pins={};counts=Counter()
    for year in (2020,2021):
        for m in range(1,13):
            f=Path(folder)/f'{symbol}-fundingRate-{year}-{m:02}.zip'
            b=f.read_bytes();s,n=Path(str(f)+'.CHECKSUM').read_text().split()
            assert n.lstrip('*')==f.name and hashlib.sha256(b).hexdigest()==s
            pins[f.name]=s
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert z.namelist()==[f.stem+'.csv']
                r=csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode()))
                assert r.fieldnames==['calc_time','funding_interval_hours','last_funding_rate']
                for x in r:
                    t=int(x['calc_time'])
                    if not START<=t<STOP:continue
                    slot=((t+STEP//2)//STEP)*STEP
                    if int(x['funding_interval_hours'])!=8 or abs(t-slot)>60000:
                        counts['off_contract']+=1;continue
                    rate=Decimal(x['last_funding_rate']); assert rate.is_finite()
                    assert slot not in data
                    data[slot]=(t,rate)
                    counts['used']+=1
                    counts['max_abs_offset_ms']=max(counts['max_abs_offset_ms'],abs(slot-t))
    return data,pins,counts
def slope(v):return int(v>0)-int(v<0)
def tok(o,b,e,delay=0):
    t=o*1000
    slots=[t-step*STEP-delay*1000 for step in (3,2,1)]
    assert slots[-1]<=t-STEP
    if not all(s in b and s in e for s in slots):return None
    assert all(max(b[s][0],e[s][0])+3600000<=t for s in slots)
    B=[b[s][1] for s in slots];E=[e[s][1] for s in slots]
    arms=tuple(slope(u-v) for u,v in zip(B,E))
    rel=-arms[2] if arms[0]==arms[1] and arms[1]*arms[2]<0 else 0
    q=slope(B[1]-B[0]);w=slope(B[2]-B[1])
    own=-w if q*w<0 else 0
    return rel,own
def toy(seq):return {STEP*k:(STEP*k,Decimal(x)) for k,x in enumerate(seq)}
assert tok(3*STEP//1000,toy([3,5,1]),toy([2,4,2]))==(1,1)
assert tok(3*STEP//1000,toy([3,5,1,-100]),toy([2,4,2,50]))==(1,1)
assert tok(3*STEP//1000,toy([3,5]),toy([2,4,2])) is None
B,bp,bc=read_market(sys.argv[5],'BTCUSDT')
E,ep,ec=read_market(sys.argv[6],'ETHUSDT')
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
out={'pins':bp|ep,'source_quality':{'BTC':bc,'ETH':ec},'years':{}}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m]; y=j['y'][m].astype(bool); p=j['prior'][m];q=j['additive'][m]
    s=[tok(int(k),B,E) for k in obs];l=[tok(int(k),B,E,D) for k in obs]
    both=np.asarray([u is not None and v is not None for u,v in zip(s,l)])
    X=np.asarray([u or (0,0) for u in s]);L=np.asarray([u[0] if u is not None else 0 for u in l])
    arms={'TWIN':np.zeros(len(obs)),'spread':X[:,0],'own':X[:,1],'lag':L}
    rr=dict(activated={k:int(sum(a!=0)) for k,a in arms.items()},available=sum(x is not None for x in s),
        full=measure(obs,y,p,q,arms),paired=measure(obs[both],y[both],p[both],q[both],{k:a[both] for k,a in arms.items()}))
    out['years'][yr]=rr
print(json.dumps(out,indent=2))
