import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
DAY=86400
BAR=3600
HASHES={'2020':'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','2021':'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','cut':'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'}
def utc(x):return int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main(inp,base):
 d={};flags={};active=None;cnt=0;last=0
 for year in ('2020','2021'):
  p=Path(inp)/f'BTCUSD_bitstamp_1min_{year}.csv.gz';assert sha(p)==HASHES[year]
  with gzip.open(p,'rt') as s:
   for row in csv.DictReader(s):
    t=int(datetime.fromisoformat(row['datetime_utc']).timestamp());assert utc(year+'-01-01')<=t<utc(str(int(year)+1)+'-01-01') and t%60==0 and t>last
    cur=t//BAR*BAR; minute=(t-cur)//60
    if cur!=active:active=cur;cnt=0;flags={};prior=None
    cnt+=1;last=t
    O,H,L,C,V=(float(row[k]) for k in ('open','high','low','close','volume'))
    assert V>=0 and min(O,H,L,C)>0
    if minute in (59,44,29):
     flags[59-minute]= (('zero_carried' if O==H==L==C==prior else 'zero_ambiguous') if V==0 else ('traded_unchanged' if C==prior else 'traded_changed'))
    if V>0:prior=C
    if minute==59 and cnt==60:assert len(flags)==3;d[cur+BAR]=flags
 assert sha(base)==HASHES['cut']
 with np.load(base,allow_pickle=False) as g:t,y,p,cut=(g[k] for k in ('t','y','prior','cut'))
 assert len(t)==43800 and np.all(t<utc('2022-01-01')) and np.all(np.diff(t)>0) and np.count_nonzero(np.diff(t)!=BAR)==1
 out={}
 for year in ('2020','2021','all'):
  ii=[i for i,a in enumerate(t) if a-BAR in d and t[i]<utc('2022-01-01') and (year=='all' or utc(year+'-01-01')<=a-BAR<utc(str(int(year)+1)+'-01-01'))]
  Y=y[ii].astype(int);C=(cut[ii]>p[ii])==Y;N=np.bincount(Y,minlength=2)
  w=50/N;ba=float(w@np.bincount(Y[C],minlength=2));R={}
  for k in (0,15,30):
   z=np.array([d[t[i]-BAR][k] for i in ii]);g={}
   for label in ('zero_carried','zero_ambiguous','traded_unchanged','traded_changed','zero_total','not_renewed'):
    q=np.char.startswith(z,'zero_') if label=='zero_total' else z!='traded_changed' if label=='not_renewed' else z==label
    n=np.bincount(Y[q],minlength=2);err=np.bincount(Y[q&~C],minlength=2)
    g[label]={'n':n.tolist(),'errors':err.tolist()}
    if label in ('zero_total','not_renewed'):g[label]['oracle_pp']=ba+float(w@err)
   R[k]=g
  out[year]={'n':len(ii),'classes':N.tolist(),'cut_ba_pct':ba,'statuses':R}
 print(json.dumps({'hashes':HASHES,'n_minutes_complete_hours':len(d),'by_origin_year':out},indent=2))
if __name__=='__main__':main(*sys.argv[1:])