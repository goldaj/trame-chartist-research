import json
from hashlib import sha256
from pathlib import Path
import numpy as np

def measure(filename, digest, key, step, N):
    source=Path(filename)
    assert sha256(source.read_bytes()).hexdigest()==digest
    with np.load(source) as zz:
        t,y,pr,q=[zz[k] for k in ('t','y','prior',key)]
    assert len(t)==N and t.max()<1640995200 and (np.diff(t)>0).all()
    utc=(t-step).astype('datetime64[s]')
    assert utc.max()<np.datetime64('2022')
    day=utc.astype('datetime64[D]').astype(int)
    rng=np.random.default_rng(20261213)
    match=(q>pr)==y; n=np.array([(y==i).sum() for i in (0,1)])
    rec=np.array([match[y==i].mean() for i in (0,1)])
    viid=(rec*(1-rec)/n).sum()/4
    witness=(rng.binomial(n,rec,size=(5000,2))/n).mean(1).var(ddof=1)/viid
    assert abs(witness-1)<.1
    out={}
    for name,key in dict(day=day,week=(day-day.min())//7,month=utc.astype('datetime64[M]')).items():
        _,i=np.unique(key,return_inverse=True)
        a=np.array([np.bincount(i,weights=(y==k)) for k in (0,1)])
        c=np.array([np.bincount(i,weights=(y==k)&match) for k in (0,1)])
        pick=rng.integers(i.max()+1,size=(5000,i.max()+1))
        den=a[:,pick].sum(axis=2);assert (den>0).all()
        ba=(c[:,pick].sum(axis=2)/den).mean(0)
        out[name]=(int(i.max()+1),float(ba.var(ddof=1)/viid),np.quantile(ba,[.025,.975]).tolist())
    return {"N":N,"ba":float(rec.mean()),"iid_var_witness":float(witness),"by_block":out}
print(json.dumps({
    "H1":measure("exotic54/private_predictions.npz","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut",3600,43800),
    "D1":measure("daily39/private_predictions.npz","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive",86400,1826)
}))

