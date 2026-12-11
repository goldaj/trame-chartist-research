"""J+1: exact paired-asset continuous token with lags and marginal controls."""
import sys,json,numpy as np
from pathlib import Path
from hashlib import sha256
from research.trame_parallel.valid_d1_paired_asset_coverage import matrices,fixture,summary
def correction(z,labels,m,ev):
    a=z[m];mu=a.mean(0);sd=np.maximum(.001,a.std(0))
    u=np.clip((a-mu)/sd,-4,4);v=np.clip((z[ev]-mu)/sd,-4,4)
    d=u.mean(0);u-=d;v-=d
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(labels[m]-labels[m].mean())/len(u))
    return v@beta,sha256(np.r_[mu,sd,d,beta].tobytes()).hexdigest()
def run():
    fixture();m=matrices();train=m["train"];mon=m["mon"];ev=m["ii"][mon]
    q=m["q"][mon];y=m["yy"];cols=m["features"];p=m["p"][mon]
    assert train.sum()>=100 and np.unique(y[train]).size==2
    arms=dict(first=cols["first"],second=cols["second"],add=cols["add"],ratio=cols["ratio"],cross=cols["joint"],lag=m["lag"]["joint"])
    pred=dict(base=q); hashes={}; closures=train&m["clos"]
    if closures.sum()>=40 and np.unique(y[closures]).size==2:
        arms["closure"]=cols["shape"]
    for k,a in arms.items():
        subset=closures if k=="closure" else train
        d,hashes[k]=correction(a,y,subset,ev)
        if k=="closure":d=np.where(m["clos"][ev],d,0.)
        pred[k]=np.clip(q+.5*d,0.,1.)
    r=summary(m["t"][mon],m["y"][mon],p,pred)
    gains={}
    for k,sub in (("vs_btc","first"),("vs_add","add"),("vs_delay","lag")):
        gains[k]=summary(m["t"][mon],m["y"][mon],p,{"base":pred[sub],"cross":pred["cross"]})["scores"]["cross"]
    return dict(pooled=r,comparisons=gains,spans=m["spans"],closure_fit="closure" in arms,reference_sha256=m["base"],weights_sha256=hashes,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
