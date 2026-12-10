"""Paired physical/event-clock overlap, using exact replayed features."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import harmonic_h1_975 as h
from research.token_grammar import harmonic_d1_887 as d

def summarize(ts,x,make):
    f,ok,_=make(ts,x)
    a,b=(f[k][:,-4] for k in ("front","eventclock"))
    same=a==b
    return dict(n=len(a),windows_ok=int(ok.sum()),same_boundary=int((same&ok).sum()),
                same_nonzero=int((same&ok&(a!=0)).sum()),
                different_position=int((~same&ok&(a!=0)&(b!=0)).sum()),
                physical_only=int((ok&(a!=0)&(b==0)).sum()),
                event_only=int((ok&(a==0)&(b!=0)).sum()),
                any_boundary_difference=int(ok.sum())-int((same&ok).sum()))

def run():
    tr=h.tr;root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1)
    t,_=tr.hourly(root,54);day,_=tr.daily_record(root,38)
    assert t["t"].max()<tr.END and day["t"].max()<tr.END
    cutoff=int(np.datetime64("2017-01-01","s").astype(int))
    start=int(np.datetime64("2013-01-01","s").astype(int))
    daytrain=ht[(ht>=start)&(ht%tr.DAY==0)&(ht<cutoff-20*tr.DAY)]
    hourtrain=ht[(ht>=start)&(ht<cutoff-20*tr.H1)]
    def train_orig(ts,step):
        _,ok=h.gather(ht,np.log(hx[:,3]),ts,step,1)
        return ts[ok]
    return dict(source=tr.SOURCE,
      d1_train=summarize(train_orig(daytrain,tr.DAY)-2*tr.DAY,hx,lambda e,x:d.make(ht,x,e)),
      h1_train=summarize(train_orig(hourtrain,tr.H1)-3*tr.H1,hx,lambda e,x:h.make(ht,x,e)),
      h1=summarize(t["t"]-3*tr.H1,hx,lambda e,x:h.make(ht,x,e)),
      d1=summarize(day["t"]-2*tr.DAY,hx,lambda e,x:d.make(ht,x,e)))
if __name__=="__main__":
    d.check_midnight(1577836800)
    print(json.dumps(run(),sort_keys=True,indent=2))
