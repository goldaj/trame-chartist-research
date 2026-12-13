import json
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from research.token_grammar import jointletter_h1 as j
PIN="2f9c0abe31143c0649ba88a0b6e139ebc222b8d96680cc0d5843fdb474537a0b"
assert sha256(Path(j.__file__).read_bytes()).hexdigest()==PIN
raw=j.dist
buf={k:[] for k in ("unigram","cross","price","lagged")}
calls=0
def evaluate(p,z):
    row=np.arange(len(z))
    z=np.asarray(z)
    p=np.broadcast_to(p,(len(z),10))
    group=np.arange(10)>=6; kind=np.arange(10)//2
    up=p[:,group].sum(1)
    true_sign=np.where(z>=6,up,1-up)
    mag=(p*(kind[None,:]==(z//2)[:,None])).sum(1)
    token=p[row,z]
    assert np.all(true_sign>=mag-1e-14)
    parts=-np.log2(np.column_stack((true_sign,mag/true_sign,token/mag,token)))
    assert np.max(abs(parts[:,:3].sum(1)-parts[:,3]))<1e-12
    return np.column_stack((parts,(p.argmax(1)>=6)!=(up>.5)))
def instrument(z,ctx,train,ev,size):
    global calls
    b,a=raw(z,ctx,train,ev,size)
    if len(z)==43800:
        k=calls%3
        buf[("cross","price","lagged")[k]].append(evaluate(a,z[ev]))
        if k==0:buf["unigram"].append(evaluate(b,z[ev]))
        calls+=1
    return b,a
j.dist=instrument
with TemporaryDirectory() as out:
    j.run(Path(out))
    met=json.loads((Path(out)/"metrics.json").read_text())
    reference=json.loads(Path("exotic435/a/metrics.json").read_text())
    assert met==reference
for k,vs in buf.items():
    a=np.concatenate(vs);assert len(a)==43056
    mean=a.mean(0)
    assert abs(mean[3]-met["letter_bpc"][k])<1e-12
    print(k,[float(x) for x in mean[:4]],int(a[:,4].sum()))
