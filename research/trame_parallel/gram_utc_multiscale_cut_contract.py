"""Shared timestamp contract for causal multiscale tokens."""
import json,numpy as np
from research.token_grammar.wickchoir import bars
from research.token_grammar import triscope as tr

def causal_bars(t,x,by,step,cut=None):
    if cut is not None:
        i=np.searchsorted(t,cut,side="right")
        t,x=t[:i],x[:i]
    assert by%step==0 and len(t)==len(x) and (np.diff(t)>0).all()
    return bars(t,x,by,step)

def fixture():
    # The input clock is already at candle close, not open.
    n=121;t=np.arange(n)*tr.H1; v=np.arange(n)+100
    x=np.c_[v,v+2,v-2,v,np.ones(n)]
    d,q=causal_bars(t,x,tr.DAY,tr.H1)
    h,r=causal_bars(t,x,6*tr.H1,tr.H1)
    dd,qq=causal_bars(h,r,tr.DAY,6*tr.H1)
    np.testing.assert_array_equal(dd,d);np.testing.assert_array_equal(qq,q)
    assert d[0]==tr.DAY and q[0].tolist()==[101,126,99,124,24]
    c=2*tr.DAY;cb,cx=causal_bars(t,x,tr.DAY,tr.H1,cut=c)
    z=x.copy();z[t>c]*=19
    b,g=causal_bars(t,z,tr.DAY,tr.H1,cut=c)
    np.testing.assert_array_equal(cb,b); np.testing.assert_array_equal(cx,g); np.testing.assert_array_equal(q[d<=c],cx)
    keep=t!=12*tr.H1;drop,dy=causal_bars(t[keep],x[keep],tr.DAY,tr.H1)
    assert tr.DAY not in drop and 2*tr.DAY in drop
    # A two-resolution token joins by close timestamp only, neither nearest-day nor row offset.
    coarse={int(a):v for a,v in zip(d,q)}
    blocks={int(a):v for a,v in zip(h,r)}
    token={a:(tuple(v),tuple(blocks[a])) for a,v in coarse.items() if a in blocks}
    assert set(token)==set(d)
    return dict(valid_days=len(d),same_direct_and_nested=True,cut=int(c),first_closed=int(d[0]),first_open=float(q[0,0]),first_close=float(q[0,3]),rejects_missing=True,time_cut_future_invariant=True,token_matches=len(token))
if __name__=="__main__":print(json.dumps(fixture(),sort_keys=True,indent=2))
