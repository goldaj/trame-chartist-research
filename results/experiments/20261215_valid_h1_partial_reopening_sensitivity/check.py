from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
from datetime import datetime,timezone
import json,sys,numpy as np
PINS=('86df540ba245643b2ee5f46bc055c57e7e7c3036','eac4f8a44e7e2292b0a939deeb50554121c536d3')
PART=[int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp()) for x in
 ('2021-04-20T05:00:00','2021-04-25T09:00:00','2021-08-13T07:00:00')]
EXPECT=[[(221,211),(174,208)],[(245,227),(170,196)]]
base,e,p,b,s1,s2=sys.argv[1:]
out={}
for l,(name,files,parent,pin) in enumerate(zip(('ETH','PAXG_BTC'),[(e,),(p,b)],(s1,s2),PINS)):
 raw=Path(parent).read_bytes()
 assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==pin
 src=raw.decode()
 src=src.replace(" d=hit[n]-b.astype(int)"," d=hit[n]-b.astype(int)\n  TAP[(B['START'],n)]=(z.copy(),seen[i].copy(),Q.copy())")
 expected=EXPECT[l];taps=[]; results=[]
 for masked in (False,True):
  tap={}
  a={'__name__':'__replay__','TAP':tap};exec(src,a);feed=a['feed']
  def wrap(*args):
   t,y,*aux=feed(*args)
   if not masked:return (t,y,*aux)
   m=~np.isin(t,PART)
   assert int((~m).sum())==3
   return (t[m],y[m],*aux)
  a['feed']=wrap
  sys.argv=[parent,base,*files]
  o=StringIO()
  with redirect_stdout(o):a['main']()
  r=json.loads(o.getvalue())
  dates=['2021-01-01','2021-07-01']
  if not masked:
   for j,dt in enumerate(dates):
    z=r[dt]['arms']['clock'];assert (z['repair'],z['harm'])==expected[j]
  taps.append(tap);results.append(r)
 out[name]={}
 for x in dates:
  key=(a['s'](x),'clock'); L,G,Q=taps[0][key]; R,F,P=taps[1][key]
  assert np.all(~F|G)
  after=results[1][x]['arms']['clock'];before=results[0][x]['arms']['clock']
  out[name][x]=dict(n=len(L),coverage_loss=int((G&~F).sum()),switches=int((L!=R).sum()),
   switches_on_missing=int(((L!=R)&~F).sum()),switches_on_remaining=int(((L!=R)&F).sum()),
   changed_probabilities=int((abs(Q-P)>1e-12).sum()), before_BA=before['BA'],after_BA=after['BA'],
   delta_Brier=after['Brier']-before['Brier'],repairs=after['repair'],harms=after['harm'])
print(json.dumps(out,indent=2))
