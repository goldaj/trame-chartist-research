from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.perpdistance_h1_230 import source,exact
H=3600;D=24*H
def pack(x):
    out=np.zeros((len(x),3));s=np.sign(x)
    for k in range(3,x.shape[1]):
        a,b,c,d=tuple(s[:,j] for j in range(k-3,k+1))
        z=(out[:,0]==0)&(a*b==-1)&(b==c)&(b==d)
        out[z]=np.c_[np.full(len(x),(k+1)/24),d,np.clip((x[:,k]-x[:,k-3])/10,-5,5)][z]
    return out

def main():
    a=np.array([[-1.,2.,3.,1.,-9.,-9.]])
    assert not pack(a[:,:3]).any()
    assert pack(a[:,:4])[0,0]==4/24 and np.array_equal(pack(a[:,:4]),pack(a))
    ref=Path("daily39/private_predictions.npz")
    assert sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as z:t,y,p,base=(z[k] for k in ("t","y","prior","additive"))
    stamp=lambda s:int(np.datetime64(s,"s").astype(int))
    folder=Path("perpdistance_sources")
    mark,index=source(folder,folder/"perpdistance-pins-2021.json")
    sel=(t>=stamp("2021-01-01"))&(t<stamp("2022-01-01"))
    t,y,p,base=t[sel],y[sel],p[sel],base[sel]
    assert len(t)==365 and (np.diff(t)==D).all()
    origin=t-D
    want=origin[:,None]-np.arange(25,0,-1)[None,:]*H
    assert (want[:,-1]+H==origin).all() and (want<origin[:,None]).all()
    a,b,c,d=(exact(k,times) for k,times in ((mark,want),(index,want),(mark,want-D),(index,want-D)))
    good=np.isfinite(np.c_[a,b,c,d]).all(1)
    true=pack(np.round(1e4*np.log(a[:,1:]/b[:,1:]),8))
    lag=pack(np.round(1e4*np.log(c[:,1:]/d[:,1:]),8))
    idx=pack(np.round(1e4*np.diff(np.log(b),axis=1),8))
    ev=good&(t>=stamp("2021-07-01"))
    trn=good&(t<stamp("2021-06-11"))
    obs={"cross":true,"duration":true[:,:1],"delayed":lag,"index_only":idx}
    preds={"base":base[ev].copy()}; cover={};rep={}
    for k,x in obs.items():
        trn_k=trn&(x[:,0]>0); close=x[ev,0]>0; outcome=base[ev].copy()
        if sum(trn_k)>=30 and close.any():
            outcome[close]=np.clip(outcome[close]+.5*fit(x,y,trn_k,np.flatnonzero(ev)[close]),0,1)
        preds[k]=outcome
        cover[k]=[int(sum(trn_k)),int(sum(close)),bool(sum(trn_k)>=30)]
        q=outcome>p[ev];r=base[ev]>p[ev];yy=y[ev]
        rep[k]=[int(sum((q==yy)&(r!=yy))),int(sum((q!=yy)&(r==yy)))]
    print(json.dumps(dict(metrics=summary(t[ev],y[ev],p[ev],preds),by_arm_train_eval_fit=cover,repairs_harms=rep),sort_keys=True))
if __name__=="__main__":main()
