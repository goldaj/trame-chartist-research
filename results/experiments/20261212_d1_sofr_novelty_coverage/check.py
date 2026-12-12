from pathlib import Path
from hashlib import sha256
from datetime import date
import numpy as np
import json,sys
from order_helper import ba
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
from calendar_input import session,FULL,D
from sofr_input import HASH
def stamp(s):return int(np.datetime64(str(s),'s').astype(int))
def go(a):
    end,x=read('H1',Path('input'),H);z=end<END;end,x=end[z],x[z]
    assert sha256(end.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,x[:,3]);tv,v=daily(end-H,x[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    yr=stamp('2021')
    tr=target<yr-20*DAY;te=(target>=stamp('2021-10-01'))&(target<END)
    model=fit(base[tr],y[tr]);q=predict(base[te],model)
    y=y[te];ref=(q>model['prior'])==y
    origins=t[i[te]];assert np.array_equal(origins,target[te]-DAY)
    raw=a.read_bytes();assert sha256(raw).hexdigest()==HASH['SOFR']
    data={date.fromisoformat(r['effectiveDate']):r for r in json.loads(raw)['refRates']}
    times=[];states=[]
    for d,r in sorted(data.items()):
        g=stamp(session(d,FULL)+D)
        if g>=END:continue
        row=[round(100*r[k]) for k in ('percentRate','percentPercentile99','percentPercentile25','percentPercentile75')]
        times.append(g);states.append([row[0],row[1]-row[0],row[3]-row[2]])
    assert len(times)==60 and len(set(times))==len(times)
    m=np.isin(times[1:],origins);d=np.diff(states,axis=0)!=0
    j=np.searchsorted(times[1:],origins);exact=np.isin(origins,times[1:])
    assert sum(exact)==m.sum()
    hist=np.zeros((len(origins),3),bool);hist[exact]=d[j[exact]]
    print('total',len(y),'edition transitions',sum(exact),'TWIN',ba(y,ref),'class totals',sum(~y),sum(y))
    for label,b in [('median',hist[:,0]),('tail',hist[:,1]),('tail alone',hist[:,1]&~hist[:,0]),('iqr',hist[:,2]),('any',hist.any(1))]:
        er=b&~ref
        print(label,sum(b),sum(er&~y),sum(er&y),ba(y,ref|b))
if __name__=='__main__':go(Path(sys.argv[1]))
