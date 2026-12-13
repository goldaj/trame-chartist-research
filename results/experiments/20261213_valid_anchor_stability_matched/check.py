from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
end=t-tr.DAY-tr.H1
u,ok=gather(ht,h,end)
def signs(t,ht,close):
    def get(x):
        j=np.minimum(np.searchsorted(ht,x),len(ht)-1)
        return close[j],ht[j]==x
    early,ok=get(t-tr.DAY)
    late,ok2=get(t)
    return (late>early).astype(float),ok&ok2
sign,match=signs(t,ht,h[:,3])
assert np.array_equal(sign[match],y[match])
cols=[]; oks=[]
for k in (-tr.H1,0,tr.H1):
    a,b=signs(t+k,ht,h[:,3]);cols.append(a);oks.append(b)
past_ok=ok.copy()
ok &=np.logical_and.reduce(oks)&(t+tr.H1<tr.END)
soft=np.mean(cols,axis=0)
assert np.all(ok)
v=h[:,3]
amp=np.abs(np.log(v[np.searchsorted(ht,t)]/v[np.searchsorted(ht,t-tr.DAY)]))
stable=soft==y
y=y.astype(bool); good=(q>p)==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
bands=np.searchsorted([.005,.01,.025],amp,side="right")
months=t.astype("datetime64[s]").astype("datetime64[M]").astype(int)
def ba(m):
    return float((good[m&y].mean()+good[m&~y].mean())/2)
def contrast(s):
    return float(w[s&good].sum()/w[s].sum()-w[~s&good].sum()/w[~s].sum())
rng=np.random.default_rng(20261207)
import json
out=dict(n=len(t),stable=int(stable.sum()),ba_stable=ba(stable),ba_unstable=ba(~stable),
         weighted_gap=contrast(stable),counts=[(int((bands==b).sum()),int(((bands==b)&~stable).sum())) for b in range(4)])
for name,keys in (("month_label",2*months+y),("month_label_amplitude",8*months+4*y+bands)):
    g=[np.flatnonzero(keys==k) for k in set(keys)]
    scores=np.zeros(2000)
    for k in g:
        s=stable[k];v=w[k]*good[k]
        local=np.array([v@np.roll(s,o) for o in range(len(k))])
        scores+=local[rng.integers(len(k),size=len(scores))]
    a=w[stable].sum(); b=w[good].sum()
    delta=scores/a-(b-scores)/(1-a)
    out[name]=dict(strata=len(g),moving_strata=int(sum(0<stable[k].sum()<len(k) for k in g)), movable=int(sum(len(k) for k in g if 0<stable[k].sum()<len(k))),mean=float(delta.mean()),ci=np.quantile(delta,[.025,.975]).tolist(),above=int((delta>=out["weighted_gap"]-1e-12).sum()))
print(json.dumps(out))
