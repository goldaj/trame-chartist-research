import hashlib, json, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
hashes={
54:"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",
193:"f113cedd6a4e31e23eef4b88a87d3bac9cadc81e3510252bd8097173b1054671",
259:"ed123072f38603e5288efaa5b32dbd1319bdc93123c354f661e3e33d7569aa9d",
367:"3b080332c4bdcf1caf0b7f2f7b22896726e318d22cb77d85c95705919a0efedb",
}
def read(i):
    path=root/f"exotic{i}"/"private_predictions.npz"
    assert hashlib.sha256(path.read_bytes()).hexdigest()==hashes[i]
    return np.load(path)
base=read(54)
t,y,prior,p=[base[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0) and np.all(t%3600==0)
d=p>prior
m=np.digitize(abs(p-prior),[.005,.01])
rows=[]
for i,keys in [(193,("minimax","equal")),(259,("needle","rotation")),(367,("cross","shift"))]:
    z=read(i)
    assert all(np.array_equal(z[k],base[k]) for k in ("t","y","prior"))
    for k in keys:
        q=z[k]
        flip=(q>prior)!=d
        g=(q-y)**2-(p-y)**2
        parts=np.array([[g[(m==j)&(flip==f)].sum()*1e6/len(y) for f in (False,True)] for j in range(3)])
        assert np.isclose(parts.sum(),g.mean()*1e6,atol=1e-10)
        rows.append(dict(arm=k,balanced_accuracy=round(50*((q[y]>prior[y]).mean()+(q[~y]<=prior[~y]).mean()),5),flips=int(flip.sum()),brier_micro=round(g.mean()*1e6,3),no_flip_flip=parts.sum(axis=0).round(3).tolist(),by_margin=parts.round(3).tolist()))
print(json.dumps(rows,ensure_ascii=False))
