"""H1-665: hold event state across origins with symmetric same-hour ties."""
from collections import deque
from datetime import datetime,timezone
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.accentsync_h1 import visible,pack
from research.token_grammar.accentties_h1 import pair,identity
PROTOCOL="74b4b2b565b4eabd15c4af0fca2a14a252e493ae"
def events(t,a,b,recent):
    w=[deque(),deque()];out=np.full((len(t),2),-1)
    for i in range(len(t)):
        if i and t[i]-t[i-1]!=tr.H1:w[0].clear();w[1].clear()
        for q in w:
            while q and t[i]-t[q[0]]>3*tr.H1:q.popleft()
        if a[i] and b[i]:out[i]=i,i;continue
        if not (a[i] or b[i]):continue
        k=0 if a[i] else 1;q=w[1-k]
        if q:
            j=q.pop() if recent else q.popleft()
            out[i,k]=i;out[i,1-k]=j
        else:w[k].append(i)
    p=out[out[:,0]>=0]
    assert len(np.unique(p[:,0]))==len(p) and len(np.unique(p[:,1]))==len(p)
    assert np.all(abs(t[p[:,0]]-t[p[:,1]])<=3*tr.H1)
    return out
def projection(out,i,sign,restrict):
    z=out[i];k=i.shape[1];p,v=z.transpose(2,0,1)
    good=p>=0;cross=good&(np.minimum(p,v)<i[:,[0]])
    if restrict:good&=~cross
    n=good.sum(1);lag=np.where(good,v-p,0)
    return (np.c_[n/k,lag.sum(1)/np.maximum(1,n)/3,
        (sign[np.maximum(p,0)]*good).sum(1)/k,abs(lag).sum(1)/np.maximum(1,n)/3],cross)
def preds(t,v,o,h,l,c):
    body=np.round(c-o,12); span=np.round(h-l,12)
    z=(span>0)&(abs(body)>=.6*span)
    b=np.zeros(len(t),bool);b[1:]=(np.diff(t)==tr.H1)&(v[:-1]>0)&(v[1:]>=1.5*v[:-1])
    return z,b,np.sign(body)
def encode(t,x,o):
    h,v,ok=visible(t,x,o);op,hi,lo,cl=h[:,-12:,:].transpose(2,0,1)
    body=np.round(cl-op,12); span=np.round(hi-lo,12)
    a=(span>0)&(abs(body)>=.6*span);b=(v[:,-13:-1]>0)&(v[:,-12:]>=1.5*v[:,-13:-1]);s=np.sign(body)
    g,h2,sg=preds(t,x[:,4],*np.log(x[:,:4]).T)
    wanted=o[:,None]-np.arange(11,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    np.testing.assert_equal(g[i[ok]],a[ok]);np.testing.assert_equal(h2[i[ok]],b[ok])
    np.testing.assert_equal(sg[i[ok]],s[ok])
    old=events(t,g,h2,False);rec=events(t,g,h2,True)
    m=np.c_[a.mean(1),b.mean(1),body.sum(1)/np.maximum(abs(body).sum(1),1e-14),s[:,-1]]
    full,cross=projection(old,i,sg,False)
    return m,full,projection(old,i,sg,True)[0],projection(rec,i,sg,False)[0],pack(pair(a,b,False,False,True),s),cross,ok
def check():
    t=np.arange(8)*tr.H1
    a=np.array([1,0,1,1,1,0,0,0],bool);b=np.array([0,1,0,1,0,1,1,0],bool)
    for recent in (False,True):
        full=events(t,a,b,recent)
        mapping=np.full(len(t),-1);z=full[full[:,0]>=0];mapping[z[:,0]]=z[:,1]
        np.testing.assert_equal(mapping,identity(pair(a[None,:],b[None,:],recent,False,True))[0])
        for k in range(1,len(a)):
            np.testing.assert_equal(full[:k],events(t[:k],a[:k],b[:k],recent))
    assert events(t[:3],a[:3],b[:3],False)[1].tolist()==[0,1]
    assert events(t[1:3],a[1:3],b[1:3],False)[1].tolist()==[1,0]
    tt=t[:2].copy();tt[1]+=tr.H1; assert (events(tt,a[:2],b[:2],False)==-1).all()
    q=np.tile([10.,14.,8.,12.,1.],(80,1));th=np.arange(80)*tr.H1;o=th[[55]]-2*tr.H1
    z=q.copy();z[54:]*=10
    for p,r in zip(encode(th,q,o),encode(th,z,o)):np.testing.assert_equal(p,r)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);m,f,r,u,v,cross,ok=encode(ht,hx,t-2*tr.H1)
    obs=dict(cross=np.c_[m,f],restricted=np.c_[m,r],margins=m,recent=np.c_[m,u],local=np.c_[m,v])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,fields in obs.items():pred[kn][te]=tr.fit(fields,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      date_stream_start=datetime.fromtimestamp(int(ht[0]),timezone.utc).isoformat(),stream_resets=int((np.diff(ht)!=tr.H1).sum()),
      windows_with_crossing=int(cross[adj].any(1).sum()),different_state_same_window=int((r[adj]!=v[adj]).any(1).sum()),
      different_words=int((f[adj]!=v[adj]).any(1).sum()),
      changed_vs_local=int(((pred["cross"]>p)!=(pred["local"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
