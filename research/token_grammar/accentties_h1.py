"""H1-663: audit event-time ties and overlapping-window state, without targets."""
from hashlib import sha256
import itertools,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.accentsync_h1 import visible,pair as original,pack
PROTOCOL="5f44fed5b9161ce549bf24bd65059b378a5e16dc"
def pair(a,b,recent,reverse=False,simultaneous=False):
    n,k=a.shape; waiting=np.zeros((2,n,k),bool);trace=np.full((n,k,2,2),-1)
    ids=np.arange(k)
    for j in range(k):
        tied=(a[:,j]&b[:,j]) if simultaneous else np.zeros(n,bool)
        trace[tied,j,0,:]=j
        for kind in ((1,0) if reverse else (0,1)):
            events=(a,b)[kind][:,j]&~tied
            ready=waiting[1-kind]&(ids>=j-3)
            hit=events&ready.any(1)
            rows=np.flatnonzero(hit)
            if recent:match=np.where(ready,ids,-1).max(1)[hit]
            else:match=np.where(ready,ids,k).min(1)[hit]
            trace[hit,j,kind,kind]=j
            trace[hit,j,kind,1-kind]=match
            waiting[1-kind,rows,match]=False
            waiting[kind,:,j]=events&~hit
    return trace

def identity(trace):
    n,k=trace.shape[:2];z=trace.reshape(n,-1,2);r,p=np.where(z[:,:,0]>=0);p1=z[r,p,0];v=z[r,p,1]
    out=np.full((n,k),-1)
    out[r,p1]=v
    assert (out>=0).sum()==len(r)
    assert np.all(abs(p1-v)<=3)
    return out
def compare(x,y,s,mask):
    p,q=identity(x),identity(y)
    return dict(pairs_differ=int((p[mask]!=q[mask]).any(1).sum()),
                counts_differ=int(((p[mask]>=0).sum(1)!=(q[mask]>=0).sum(1)).sum()),
                features_differ=int((pack(x,s)[mask]!=pack(y,s)[mask]).any(1).sum()))
def overlap(trace,idx):
    m=identity(trace);a=m[idx,1:];b=m[idx+1,:-1]
    a=np.where(a>=1,a-1,-1);b=np.where((b>=0)&(b<m.shape[1]-1),b,-1)
    return int((a!=b).any(1).sum())
def check():
    z=np.array(list(itertools.product(range(4),repeat=6)))
    a=(z&1)>0;b=(z&2)>0
    xt=identity(pair(a,b,False));yt=identity(pair(a,b,True))
    assert np.array_equal(xt,identity(pair(a,b,False,True)))
    d=(yt!=identity(pair(a,b,True,True))).any(1).sum()
    assert d==2228
    for recent in (False,True):
        np.testing.assert_equal(pair(a,b,recent),original(a,b,recent))
        np.testing.assert_equal(identity(pair(a,b,recent,False,True)),identity(pair(a,b,recent,True,True)))
    g=(identity(pair(a,b,False,False,True))!=identity(pair(a,b,True,False,True))).any(1).sum()
    assert g==706
    a=np.array([[1,0,1]],bool);b=np.array([[0,1,0]],bool)
    assert identity(pair(a,b,False))[0].tolist()==[1,-1,-1]
    assert identity(pair(a[:,1:],b[:,1:],False))[0].tolist()==[-1,0]
    return [int(d),int(g)]
def main():
    fixtures=check()
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    with np.load("exotic657/a/private_predictions.npz") as cache:
        t,mask=cache["t"],cache["adjustable"]
    assert t.size==43800 and mask.sum()==43056 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,v,ok=visible(ht,hx,t-2*tr.H1)
    assert ok.all()
    op,hi,lo,cl=x[:,-12:,:].transpose(2,0,1)
    body=np.round(cl-op,12); span=np.round(hi-lo,12)
    a=(span>0)&(abs(body)>=.6*span)
    b=(v[:,-13:-1]>0)&(v[:,-12:]>=1.5*v[:,-13:-1])
    s=np.sign(body)
    traces={}
    for recent in (False,True):
        k="recent" if recent else "oldest"
        f=pair(a,b,recent);np.testing.assert_equal(f,original(a,b,recent))
        traces[k]=[f,pair(a,b,recent,True),pair(a,b,recent,False,True)]
        np.testing.assert_equal(identity(traces[k][2]),identity(pair(a,b,recent,True,True)))
    idx=np.flatnonzero(mask[:-1]&mask[1:]&(np.diff(t)==tr.H1))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      audit_origin_grid_sha256=sha256(t.tobytes()+mask.tobytes()).hexdigest(),
      h1_sha256=tr.SOURCE,adjustable_windows=int(mask.sum()),adjacent_window_pairs=int(len(idx)),
      coincident_bars=int((a[mask]&b[mask]).sum()),windows_with_coincidence=int((a[mask]&b[mask]).any(1).sum()),
      fixtures_4096=dict(oldest_reversed_changed=0,recent_reversed_changed=fixtures[0],unordered_oldest_vs_recent=fixtures[1]),
      reversed_reading={k:compare(v[0],v[1],s,mask) for k,v in traces.items()},
      common_tie_vs_original={k:compare(v[0],v[2],s,mask) for k,v in traces.items()},
      age_rule_original=compare(traces["oldest"][0],traces["recent"][0],s,mask),
      age_rule_common_ties=compare(traces["oldest"][2],traces["recent"][2],s,mask),
      local_resets_changed_pairs={k:overlap(v[2],idx) for k,v in traces.items()},
      ambiguous_intrabar_order_inferred=False,no_fit=True,targets_read=False,reserve_opened=False)
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=="__main__":main()
