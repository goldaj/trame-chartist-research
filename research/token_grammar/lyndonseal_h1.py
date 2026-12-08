"""H1-675: market-input-only audit of a strictly sealed Duval stream."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.lyndoncut_d1 import factors

PROTOCOL="14deb15c7b5b40629459da9acb38c5c88f8978d8"
class Stream:
    def __init__(self,cap=None):
        self.a=[];self.i=0;self.j=1;self.k=0;self.cap=cap
    def open(self):
        return len(self.a)-self.i
    def add(self,x):
        self.a.append(x);n=len(self.a);out=[]
        while self.j<n:
            i,j,k=self.i,self.j,self.k
            if self.a[k]>self.a[j]:
                width=j-k
                while self.i<=k:
                    out.append((self.i,self.i+width-1,n-1,False))
                    self.i+=width
                self.j=self.i+1;self.k=self.i
            else:
                self.k=i if self.a[k]<self.a[j] else k+1
                self.j+=1
        if self.cap is not None and self.open()>=self.cap:
            for width in factors(self.a[self.i:]):
                out.append((self.i,self.i+width-1,n-1,True));self.i+=width
            assert self.i==n
            self.j=n+1;self.k=n
        return out
def replay(a,cap=None):
    s=Stream(cap);e=[]
    for w in a:e.extend(s.add(w))
    return e,tuple(s.a[s.i:])
def check():
    assert replay([0,0,0])==( [],(0,0,0))
    assert factors([0,0,0])==[1,1,1] and factors([0,0,0,1])==[4]
    assert replay([0,1,0,0])[0]==[(0,1,3,False)]
    assert replay([0]*32,32)[0]==[(i,i,31,True) for i in range(32)]
    suffixes=[w for n in range(1,4) for w in product(range(3),repeat=n)]
    tested=0;naive=0
    for n in range(1,9):
        for seed in product(range(3),repeat=n):
            e,_=replay(seed)
            s=[b-a+1 for a,b,_,_ in e]
            closed=factors(seed)
            for w in suffixes:
                v=factors(seed+w)
                assert v[:len(s)]==s
                naive+=int(v[:len(closed)]!=closed)
                tested+=1
    assert tested==383760
    b=[1,0,-1]*18+[0]*35
    for cap in (None,32):
        whole,_=replay(b,cap)
        for k in range(len(b)+1):
            short,tail=replay(b[:k],cap)
            assert short==[e for e in whole if e[2]<k]
            assert tail==tuple(b[short[-1][1]+1 if short else 0:k])
    return dict(comparisons=tested,sealed_changes=0,naive_changes=naive)
def verify_batch_unbounded(t,z):
    # Independent batch parser; ending the file is deliberately not a certificate.
    breaks=np.flatnonzero(np.diff(t)!=tr.H1)+1
    begins=np.r_[0,breaks];stops=np.r_[breaks,len(t)]
    size=0;last=None
    for start,stop in zip(begins,stops):
        a=z[start:stop].tolist();n=len(a);i=0;truth=[]
        while i<n:
            j=i+1;k=i
            while j<n and a[k]<=a[j]:
                k=i if a[k]<a[j] else k+1
                j+=1
            if j==n:break
            width=j-k
            while i<=k:
                truth.append((i,i+width-1,j,False));i+=width
        tested,tail=replay(a)
        assert tested==truth and len(tail)==n-i
        size+=len(truth)
        if truth:last=int(t[start+truth[-1][2]])
    return dict(certified_source_wide=size,last_seal_utc=str(np.datetime64(last,"s")) if last is not None else None)
def audit(t,z,admit,cap):
    s=Stream(cap);start=0;prev=None;closed=None;ages=[];opens=[];emits=0;forced=[]
    times=[];result=[];reset=0;period=set(admit.tolist())
    for i,(h,w) in enumerate(zip(t,z)):
        if prev is not None and h-prev!=tr.H1:
            s=Stream(cap);start=i;reset+=1;closed=None
        prev=h
        e=s.add(int(w))
        if e:closed=e[-1][1]+start
        if h not in period:continue
        times.append(int(h));opens.append(s.open());emits+=int(bool(e))
        if closed is not None:ages.append(int(h-t[closed])//tr.H1)
        result.append((None if closed is None else int(t[closed]),s.open(),
                       tuple((a+start,b+start,f) for a,b,_,f in e)))
        for a,b,c,f in e:
            assert c+start==i and a<=b<=c
            forced.append((b+start,c-b,int(f)))
    assert times==admit.tolist()
    def stats(x):
        return dict(n=len(x),median=float(np.median(x)),p90=float(np.quantile(x,.9)),maximum=int(max(x))) if len(x) else dict(n=0)
    return dict(resets=reset,origin_emissions=emits,open_suffix=stats(opens),latest_age=stats(ages),
                strict_delay=stats([delay for _,delay,f in forced if not f]),
                forced_delay=stats([delay for _,delay,f in forced if f]),
                forced_origins=sum(any(f for _,_,f in r[2]) for r in result),
                confirmed_in_last16=sum(a<16 for a in ages)),{k for k,_,_ in forced},result
def run():
    synthetic=check()
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    t,raw=read("H1",folder,tr.H1);keep=(t>int(np.datetime64("2012-01-01","s").astype(int)))&(t<tr.END)
    t=t[keep];op,hi,lo,cl=np.log(raw[keep,:4]).T
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    # Access only the timestamp member of the pinned reference archive.
    with np.load(Path("exotic54/private_predictions.npz"),allow_pickle=False) as archive:
        admit=archive["t"]-2*tr.H1
    assert len(admit)==43800 and admit.max()<tr.END and np.all(np.diff(admit)>0)
    external_check=verify_batch_unbounded(t,z)
    full,f,r=audit(t,z,admit,None);capped,g,s=audit(t,z,admit,32)
    fi=np.searchsorted(t,admit)
    counts=Counter(len(factors(z[i-15:i+1].tolist())) for i in fi)
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,origin_sha256=sha256(admit.astype("<i8").tobytes()).hexdigest(),
      n=len(admit),source_bars=len(t),synthetic=synthetic,batch_crosscheck=external_check,unbounded=full,capped=capped,
      changed_origin_states=sum(a!=b for a,b in zip(r,s)),boundary_changes=len(f^g),
      closed_window_local_factor_count=dict(counts),predictive_fit=False)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
