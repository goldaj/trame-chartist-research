from pathlib import Path
import sys,hashlib,json
import numpy as np
p=Path(sys.argv[1]);M=p/'manifest.json'
pin="911a7c43d3db1f449958c920e1035696e98f011f2a8868c61b7c6c71742788c4"
assert hashlib.sha256(M.read_bytes()).hexdigest()==pin
manifest=json.loads(M.read_bytes());S={}
for d,o in manifest.items():
    if o['status'] not in ('200','cache'):continue
    raw=(p/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==o['sha']
    z=json.loads(raw)
    labs=('SUM OF ALL PRODUCTS','INDEX OPTIONS','EQUITY OPTIONS','EXCHANGE TRADED PRODUCTS')
    v=np.array([[[int(x[k]) for k in ('call','put')] for x in z[l]] for l in labs])
    assert all([x['name'] for x in z[l]]==['VOLUME','OPEN INTEREST'] for l in labs)
    S[d]=v
res={}
for mo in ('2020-01','2020-02'):
    D=[d for d in sorted(manifest) if d.startswith(mo)]
    R=[]
    for a,d,b in zip(D,D[1:],D[2:]):
        if any(c not in S for c in (a,d,b)):continue
        n=S[d][:,0];x=S[b][:,1]-S[d][:,1];old=S[d][:,1]-S[a][:,1]
        assert n.shape==(4,2) and (n>0).all()
        R.append([x,old,n])
    X,W,V=np.array(R).transpose(1,0,2,3)
    res[mo]=dict(days=len(X),median_abs_delta_to_volume=np.median(abs(X)/V,axis=0).tolist(),sign_diff=(np.sign(X)!=np.sign(W)).sum(0).tolist(),
        opposite=(X*W<0).sum(0).tolist(),impossible_correct=(abs(X)>V).sum(0).tolist(),
        impossible_wrong=(abs(W)>V).sum(0).tolist(),day_any_failure=int((abs(X)>V).any((1,2)).sum()),
        total_put_minus_call_net_nonzero=int(((X[:,0,1]-X[:,0,0])!=0).sum()))
print(json.dumps(dict(manifest_pin=pin,results=res),indent=2))
