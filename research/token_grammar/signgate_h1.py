"""Decouple the sign decoder from the price type and volume of an hourly letter."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.jointletter_h1 import encode, dist, check as check_letter
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="46a92f18aa286fe6da3e895b8534d86cbcc11c37"
SIGN=np.arange(10)>=6

def sign_joint(j,s):
    j=j.copy()
    j[:,~SIGN]*=((1-s)/j[:,~SIGN].sum(1))[:,None]
    j[:,SIGN]*=(s/j[:,SIGN].sum(1))[:,None]
    return j

def sign_fit(z,c,train,ev,prior):
    h=np.zeros((4,2)); np.add.at(h,(c[train],(z[train]>=6).astype(int)),1)
    return (h[c[ev],1]+10*prior)/(h[c[ev]].sum(1)+10)

def components(a,z):
    z=np.asarray(z); n=np.arange(len(z)); s=SIGN[z]; m=a[:,SIGN].sum(1)
    sm=np.where(s,m,1-m)
    ty=a.reshape(-1,5,2).sum(2)[n,z//2]
    vn=a[n,z]
    return -np.log2(np.c_[sm,ty/sm,vn/ty])

def check():
    check_letter()
    a=np.arange(1,21,dtype=float).reshape(2,10); a/=a.sum(1,keepdims=True)
    b=sign_joint(a,np.array([.25,.75]))
    np.testing.assert_allclose(b.sum(1),1)
    np.testing.assert_allclose(b[:,SIGN].sum(1),[.25,.75])
    np.testing.assert_allclose(components(a,[0,8])[:,1:],components(b,[0,8])[:,1:])
    x=np.array([0,5,6,9]);c=(x[:2]>=6).astype(int)*2+(x[2:]>=6)
    assert c[0]==c[1] and x[0]*10+x[2]!=x[1]*10+x[3]
    z=np.array([1,7,5,2]);ctx=np.array([0,0,1,1]);train=np.array([True,True,False,False])
    before=sign_fit(z,ctx,train,~train,.5);z[~train]=9
    np.testing.assert_array_equal(before,sign_fit(z,ctx,train,~train,.5))

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);letters,known=encode(ht,hx[:,3],hx[:,4])
    k=np.minimum(np.searchsorted(ht,t),len(ht)-1);ks=np.maximum(k[:,None]-np.arange(5),0)
    ok=(k>=4)&known[ks].all(1)&(ht[ks]==t[:,None]-np.arange(5)*tr.H1).all(1)
    l=letters[ks];z=l[:,0]; assert np.array_equal(y[ok],SIGN[z[ok]])
    sj=SIGN[l].astype(int)
    recent=sj[:,2]*2+sj[:,1];old=sj[:,4]*2+sj[:,3]; joint=l[:,2]*10+l[:,1]
    pred={k:q.copy() for k in ("base","joint","cross","stale")}
    loss={k:[] for k in ("unigram","joint","cross","stale")};acc={k:[] for k in loss}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        b,a=dist(z,joint,train,ev,100);m=b[SIGN].sum()
        probs=dict(unigram=np.broadcast_to(b,a.shape),joint=a,
          cross=sign_joint(a,sign_fit(z,recent,train,ev,m)),
          stale=sign_joint(a,sign_fit(z,old,train,ev,m)))
        for key,dst in probs.items():
            loss[key].extend(components(dst,z[ev]));acc[key].extend(dst.argmax(1)==z[ev])
            if key!="unigram": pred[key][ev]=np.clip(q[ev]+.5*(dst[:,SIGN].sum(1)-m),0,1)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      sign_labels_exact=True,letter_bpc_components_order=["sign","price_type_given_sign","volume_given_type"],
      letter_bpc_components={k:np.asarray(v).mean(0).tolist() for k,v in loss.items()},
      letter_top1={k:float(np.mean(v)) for k,v in acc.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)

if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
