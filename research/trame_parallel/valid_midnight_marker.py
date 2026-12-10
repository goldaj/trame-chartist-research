"""Regression preflight for close-stamped grouping of complete UTC days."""
from datetime import datetime, timezone
import json
import numpy as np
from research.token_grammar.wickchoir import bars
from research.trame_parallel.gram_close_contract import H,DAY,index_at_closes,aggregate

def check_midnight(anchor):
    cutoff=anchor+DAY
    t=anchor+np.arange(-1,26,dtype=np.int64)*H
    v=np.tile([10.,11.,9.,10.,0.],(len(t),1))
    v[np.isin(t,[anchor,cutoff,cutoff+H]),4]=(100.,7.,1000.)
    expected=np.array([cutoff])
    ix,ok=index_at_closes(t,expected,H,24)
    assert bool(ok[0]) and t[ix[0,0]]-H==anchor and t[ix[0,-1]]==cutoff
    actual,good=aggregate(t,v,expected,H,24)
    ts,ds=bars(t,v,DAY,H)
    assert bool(good[0]) and sum(ts==cutoff)==1
    np.testing.assert_array_equal(actual,ds[ts==cutoff])
    wrong=v[(t>=anchor)&(t<cutoff),4]
    assert len(wrong)==len(ix[0])==24 and wrong.sum()==100.
    assert actual[0,4]==7.
    new=v.copy();new[t>cutoff,4]=1600.
    z,g=aggregate(t,new,expected,H,24)
    assert bool(g[0])
    np.testing.assert_array_equal(z,actual)
    tt,new=bars(t,new,DAY,H)
    np.testing.assert_array_equal(new[tt==cutoff],actual)
    k=t!=anchor+12*H
    broken,filled=aggregate(t[k],v[k],expected,H,24)
    assert not bool(filled[0]) and np.isnan(broken[0]).all()
    ts,_=bars(t[k],v[k],DAY,H)
    assert not (ts==cutoff).any()
    return dict(correct=7,wrong_clock=100,uses_future=False,missing_rejected=True)

def main():
    m={d:check_midnight(int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp()))
       for d in ("2019-01-02","2020-03-08","2021-11-07")}
    print(json.dumps(m,indent=2,sort_keys=True))

if __name__=="__main__":main()
