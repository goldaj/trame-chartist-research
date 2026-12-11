import json
from datetime import datetime,time,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
from research.token_grammar.triscope import daily_record,DAY,END
from research.s3r_d1.twin import read,files,SOURCE,daily
from hashlib import sha256
ROWS=[["2018-03-22","2018-03-26"],["2018-03-19","2018-03-21"],["2018-03-15","2018-03-19"],["2018-03-02","2018-03-02"],["2018-02-15","2018-02-20"],["2018-02-12","2018-02-14"],["2018-02-09","2018-02-13"],["2018-02-08","2018-02-09"],["2018-02-06","2018-02-06"],["2018-02-01","2018-02-02"],["2018-01-22","2018-01-22"],["2018-01-19","2018-01-22"],["2018-01-12","2018-01-17"],["2018-01-08","2018-01-09"],["2017-12-22","2017-12-26"],["2017-12-18","2017-12-20"],["2017-12-15","2017-12-18"],["2017-12-06","2017-12-06"],["2017-12-04","2017-12-04"],["2017-12-01","2017-12-04"],["2017-11-30","2017-12-04"],["2017-11-15","2017-11-20"],["2017-11-13","2017-11-15"],["2017-10-19","2017-10-23"],["2017-10-16","2017-10-18"],["2017-10-11","2017-10-13"],["2017-09-21","2017-09-25"],["2017-09-19","2017-09-20"],["2017-09-15","2017-09-18"],["2017-09-13","2017-09-15"],["2017-08-17","2017-08-21"],["2017-08-16","2017-08-18"],["2017-08-14","2017-08-16"],["2017-08-02","2017-08-04"],["2017-07-20","2017-07-24"],["2017-07-18","2017-07-20"],["2017-06-22","2017-06-26"],["2017-06-20","2017-06-22"],["2017-06-19","2017-06-21"],["2017-06-16","2017-06-19"],["2017-05-18","2017-05-22"],["2017-05-16","2017-05-18"],["2017-05-03","2017-05-05"],["2017-04-21","2017-04-24"],["2017-04-17","2017-04-20"],["2017-03-22","2017-03-27"],["2017-03-21","2017-03-23"],["2017-03-17","2017-03-20"],["2017-02-16","2017-02-21"],["2017-02-13","2017-02-16"],["2017-01-23","2017-01-24"],["2017-01-20","2017-01-23"],["2017-01-17","2017-01-19"]]
def at(v,shift=0):
 d=datetime.fromisoformat(v).date()+timedelta(days=1+shift)
 return int(datetime.combine(d,time(),ZoneInfo('America/Chicago')).timestamp())
def ba(a,y):
 return float(.5*(a[y].mean()+a[~y].mean()))
def audit():
 d,pin=daily_record(Path('.'),38);t,y,p,q=[d[k] for k in ('t','y','prior','additive')]
 root=Path('input');assert sha256(files(root,'H1')[0].read_bytes()).hexdigest()==SOURCE
 rt,rp,_=read('H1',root);tt,pp=daily(rt,rp);idx=np.searchsorted(tt,t)
 assert np.array_equal(tt[idx],t) and np.array_equal(tt[idx-1],t-DAY) and np.array_equal(y,pp[idx,-1]>pp[idx-1,-1])
 y=y.astype(bool);ori=t-DAY;assert len(t)==1826 and max(t)<END
 stamp=lambda v:int(np.datetime64(v,'s').astype(int))
 local=(ori>=stamp('2017-01-01'))&(ori<stamp('2018-04-01'))
 basic=(q>p)==y
 bank={'notice':sorted(set(at(a) for a,b in ROWS)),'effective':sorted(set(at(b) for a,b in ROWS)),
        'delay7':sorted(set(at(a,7) for a,b in ROWS))}
 assert len(ROWS)==53 and len(bank['effective'])==50
 arms={}
 for name,clock in bank.items():
  g=np.asarray(clock);j=np.searchsorted(g,ori,side='right')-1
  age=ori-g[np.maximum(j,0)]
  for span in (24,72):
   eligible=local&(j>=0)&(age>=0)&(age<span*3600)
   oracle=basic|eligible
   arms[f'{name}_{span}']=dict(covered=int(eligible.sum()),existing_errors=int((eligible&~basic).sum()),oracle_all=ba(oracle,y),oracle_local=ba(oracle[local],y[local]))
 return dict(no_fit=True,baseline_all=ba(basic,y),baseline_local=ba(basic[local],y[local]),n_all=len(t),n_local=int(local.sum()),reference_sha256=pin,input_sha256=SOURCE,arms=arms)
if __name__=='__main__':print(json.dumps(audit(),sort_keys=True,indent=2))
