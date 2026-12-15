from pathlib import Path
from hashlib import sha256
from datetime import datetime, time, timezone, timedelta
from zoneinfo import ZoneInfo
import sys
import openpyxl
for p0,sha in zip(sys.argv[3:5],["fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609",
       "6158fe061129ad2054d7eedc92fa219d77f36dc8664ea1baca4c8ea9a0518d8b"]):
    assert sha256(Path(p0).read_bytes()).hexdigest()==sha
parent_text=Path(sys.argv[4]).read_text()
exec(compile(parent_text.split('\nassert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[4],'exec'))
XLSX=Path(sys.argv[5])
assert sha256(XLSX.read_bytes()).hexdigest()=="5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1"
Xbook=openpyxl.load_workbook(XLSX,read_only=True,data_only=True)
sheet=Xbook['US GLD Historical Archive']
assert next(sheet.values)[:2]==('Date','Closing Price')
n=0
for (s,) in sheet.iter_rows(min_row=2,max_col=1,values_only=True):
    d=datetime.strptime(s,'%d-%b-%Y').date()
    if d.year>=2022:break
    n+=1
days=[]; values=[]
for s,v in sheet.iter_rows(min_row=2,max_row=n+1,max_col=2,values_only=True):
    d=datetime.strptime(s,'%d-%b-%Y').date();assert d.year<=2021
    if d.year>=2019 and v!='US Holiday':
        assert d.weekday()<5 and isinstance(v,(float,int)) and v>0
        days.append(d); values.append(v)
Xbook.close()
assert days==sorted(set(days))
ix={d:i for i,d in enumerate(days)}
assert hashlib.sha256(pred.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
j=np.load(pred);t=j['t'];o=t-D
assert len(t)==1826 and t.max()<END and np.all(o%D==0)
PINS[2019]='0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'
btc=load_bs(2019)|load_bs(2020)|load_bs(2021)
NY=ZoneInfo('America/New_York')
def anchor(d):
    return int(datetime.combine(d,time(16),tzinfo=NY).timestamp())
assert anchor(datetime(2020,1,6).date())%D==21*H
assert anchor(datetime(2020,7,6).date())%D==20*H
def classify(stamp,btc):
    d=(datetime.fromtimestamp(int(stamp),timezone.utc)-timedelta(days=1)).date()
    i=ix.get(d,-1)
    if i<1 or (days[i]-days[i-1]).days>4:return None
    a,b,c=anchor(days[i-1]),anchor(days[i]),int(stamp)-H
    assert a<b<c<int(stamp)
    guard=(a,b,c)
    if not all(q in btc for q in guard):return None
    gold=int(np.sign(values[i]-values[i-1]))
    intra=int(np.sign(btc[b][1]-btc[a][1]))
    after=int(np.sign(btc[c][1]-btc[b][1]))
    opp=gold*intra==-1
    return (gold,after,gold if opp else 0,gold if opp and gold==after else 0,gold if opp and gold*after==-1 else 0, intra)
p1=next(int(z) for z in o if classify(z,btc) is not None)
toy={k:v for k,v in btc.items() if p1-5*D<k<p1}
assert classify(p1,btc)==classify(p1,{**toy,p1:(1e30,1e30,1e30,1e30)})
R={}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m]; y=j['y'][m].astype(bool); p=j['prior'][m];q=j['additive'][m]
    vals=[classify(x,btc) for x in obs]
    A=np.array([v if v is not None else (0,0,0,0,0,0) for v in vals])
    arms={nm:A[:,k] for k,nm in enumerate(('gold','after','conflict','confirmed','persistent'))}
    arms['TWIN']=np.zeros(len(obs))
    S=measure(obs,y,p,q,arms)
    R[yr]=dict(qualified=sum(v is not None for v in vals),
               activations={n:int(sum(k!=0)) for n,k in arms.items()},
               gold_btc_same_nonzero=int(sum(A[:,0]*A[:,5]==1)), score=S)
print(json.dumps(R,indent=2))
