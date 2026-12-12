from pathlib import Path
import numpy as np
from h1_pilot import go as h1, ba
from d1_pilot import go as d1
import sys
def run(p):
    th,yh,h=h1(p);td,yd,d=d1(p)
    assert len(th)==4416 and len(td)==184
    for target,labels,data,ref,codes in [(th,yh,h,'CUT',[54.950,54.541,54.511,54.693,54.441,54.907]),(td,yd,d,'TWIN',[54.477,52.862,52.336,52.933,52.336,53.879])]:
        assert np.all(target<np.datetime64('2022','s').astype(int))
        assert [round(ba(labels,v==labels),3) for v in data.values()]==codes
    days=(th+86399)//86400*86400
    full=np.array([np.sum(days==t)==24 for t in td])
    assert full.sum()==183 and not full[0]
    td,yd=td[full],yd[full]
    adj=np.searchsorted(td,days)
    good=(adj<len(td))&(td[np.minimum(len(td)-1,adj)]==days)
    refh=(h['CUT']==yh);refd=(d['TWIN'][full]==yd)
    for k in ('nominal','TIPS','compensation','SPF','clock'):
        eh=(h[k]==yh).astype(int)-refh
        ed=(d[k][full]==yd).astype(int)-refd
        hf=np.bincount(adj[good],weights=(eh[good]!=0),minlength=len(td))>0
        hs=np.bincount(adj[good],weights=eh[good],minlength=len(td))
        df=ed!=0; both=hf&df
        print(k,int(hf.sum()),int(df.sum()),int(both.sum()),int((hf|df).sum()),
              int((hs[both]*ed[both]>0).sum()),int((hs[both]*ed[both]==0).sum()),int((hs[both]*ed[both]<0).sum()))
if __name__=='__main__':run(Path(sys.argv[1]))
