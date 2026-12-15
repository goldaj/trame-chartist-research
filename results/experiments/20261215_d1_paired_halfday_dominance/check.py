from pathlib import Path
import sys
# Reuse only imports and the past-only Bitstamp decoder, not the H1 prediction logic.
reader=Path(sys.argv[3]).read_text()
assert '\ndef load_bn(' in reader
exec(compile(reader.split('\ndef load_bn(',1)[0],sys.argv[3],'exec'))
D=24*H
def encode(r):
    a,b=r[:12],r[12:]
    trend=np.sign(np.sum(r))
    def vote(bb):
        d=bb-a;n1=sum(d>0);n2=sum(d<0)
        return 1 if n1>=8 and trend==-1 else -1 if n2>=8 and trend==1 else 0
    net=np.sign(sum(b)-sum(a))
    return vote(b),vote(np.roll(b,5)),int(net if net*trend==-1 else 0)
assert encode(np.array([0]*8+[4]*3+[-100]+[1]*8+[-1]*4))[:2]==(1,0)
def arm(o,book):
    tt=[o-H-k*H for k in range(23,-1,-1)]
    assert tt[-1]==o-H and np.all(np.diff(tt)==H)
    if not all(j in book for j in tt):return None
    r=[np.log(book[j][1])-np.log(book[j][0]) for j in tt]
    return encode(np.asarray(r))
fixture={k:(1,1.1,1.2,.9) for k in range(0,30*H,H)}
assert arm(26*H,fixture)==arm(26*H,{**fixture,26*H:(42,.01,42,.01)})
def measure(o,y,prior,base,arms):
    hit=(base>prior)==y;wt=np.where(y,.5/sum(y),.5/sum(~y))
    _,g=np.unique(o.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=y),np.bincount(g,weights=~y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,s in arms.items():
        z=(s!=0)&((base>prior)!=(s>0))&(base!=prior)
        q=base.copy();q[z]=expit(2*logit(prior[z])-logit(np.clip(q[z],1e-10,1-1e-10)))
        ok=(q>prior)==y;diff=ok.astype(int)-hit.astype(int);assert np.all((diff!=0)==z)
        num=np.stack([np.bincount(g,weights=diff*y),np.bincount(g,weights=diff*~y)],axis=1)
        R[k]=dict(ba=float(wt@ok),brier=float(np.mean((q-y)**2)),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
              pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    return dict(n=len(o),months=len(den),arms=R)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D
assert len(t)==1826 and max(t)<END and np.all(np.diff(t)>0) and np.all(o%D==0)
book=load_bs(2020)|load_bs(2021)
out={}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m]; y=j['y'][m].astype(bool); p=j['prior'][m];q=j['additive'][m]
    S=[arm(k,book) for k in obs];X=np.asarray([s if s is not None else (0,0,0) for s in S])
    both=(X[:,0]!=0)&(X[:,1]!=0)
    # Both active forecasts always have the same sign: each opposes the same complete-day move.
    assert np.all(X[both,0]==X[both,1])
    arms={'TWIN':np.zeros(len(obs)),'vote':X[:,0],'rotation':X[:,1],'net_contrast':X[:,2]}
    pair={k:v[both] for k,v in arms.items() if k!='net_contrast'}
    out[yr]=dict(qualified=sum(s is not None for s in S),activations={k:int(sum(v!=0)) for k,v in arms.items()},
        both_and_disagree=int(sum(both&(X[:,0]!=X[:,1]))),
        full=measure(obs,y,p,q,arms),paired=measure(obs[both],y[both],p[both],q[both],pair) if len(np.unique(y[both]))==2 else None)
print(json.dumps(out,indent=2))
