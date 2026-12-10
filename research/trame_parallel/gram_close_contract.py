"""Explicit close-time indexing for OHLCV token clocks."""
import json
from datetime import datetime,timezone
import numpy as np
H=3600
DAY=24*H

def index_at_closes(t,ends,width,count):
    t=np.asarray(t);ends=np.asarray(ends)
    if (t.ndim!=1 or ends.ndim!=1 or len(t)<1 or
        not np.issubdtype(t.dtype,np.integer) or not np.issubdtype(ends.dtype,np.integer) or
        width<1 or count<1 or np.any(np.diff(t)<=0) or np.any(t%width) or np.any(ends%width)):
        raise ValueError("expected ordered unique UTC close timestamps on one clock")
    grid=ends[:,None]-width*np.arange(count-1,-1,-1)
    ix=np.clip(np.searchsorted(t,grid),0,len(t)-1)
    return ix,(t[ix]==grid).all(1)

def aggregate(t,ohlcv,ends,width,count):
    ix,ok=index_at_closes(t,ends,width,count)
    v=ohlcv[ix]
    ok&=np.isfinite(v).all((1,2))
    ans=np.c_[v[:,0,0],v[:,:,1].max(1),v[:,:,2].min(1),v[:,-1,3],v[:,:,4].sum(1)]
    ans[~ok]=np.nan
    return ans,ok

def main():
    minute=60*np.arange(1,1441)
    val=np.arange(len(minute)).astype(float)+10
    px=np.c_[val,val+1,val-1,val,np.ones(len(val))]
    end=np.arange(H,DAY+1,H)
    h,ok=aggregate(minute,px,end,60,60)
    p,go=aggregate(minute,px,np.arange(300,DAY+1,300),60,5)
    b,bo=aggregate(np.arange(300,DAY+1,300),p,end,300,12)
    assert ok.all() and go.all() and bo.all()
    np.testing.assert_array_equal(h,b)
    d,good=aggregate(end,h,np.array([DAY]),H,24)
    nd,ng=aggregate(minute,px,np.array([DAY]),60,1440)
    assert good[0] and ng[0]
    np.testing.assert_array_equal(d,nd)
    assert index_at_closes(end,np.array([DAY]),H,24)[1][0]
    assert not index_at_closes(end[:-1],np.array([DAY]),H,24)[1][0]
    assert not index_at_closes(np.delete(end,12),np.array([DAY]),H,24)[1][0]
    for v in (np.r_[end,end[-1]],end+1,end[::-1]):
        try:index_at_closes(v,np.array([DAY]),H,24)
        except ValueError:pass
        else:raise AssertionError("incorrect input silently accepted")
    p2=px.copy();p2[60]=[99999,99999,99999,99999,99999]
    h2,g2=aggregate(minute,p2,end,60,60);assert g2.all()
    np.testing.assert_array_equal(h2[0],h[0]);assert not np.array_equal(h2[1],h[1])
    for day in ("2020-03-08","2021-11-07"):
        t0=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())
        ix,ok=index_at_closes(t0+end,np.array([t0+DAY]),H,24)
        assert ix.tolist()==[list(range(24))] and ok[0]
    print(json.dumps({"direct_vs_composed_equal":True,"test_days_including_dst":2,
        "minute_fixture_count":len(minute),"bad_clocks_rejected":3,"utc_day_final_close_hour":0},indent=2,sort_keys=True))
if __name__=="__main__":main()
