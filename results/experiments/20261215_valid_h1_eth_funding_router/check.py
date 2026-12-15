import sys,hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='fd0a195301a872f2e2b05b6f03a218104b98f3667a5032e28ea83cc6e96438bd'
exec(compile(src.decode().split('\n*spot,fr=',1)[0],sys.argv[3],'exec'))
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
d=np.load(f);t=d['t'];y=d['y'].astype(bool);p=d['prior'];B=d['cut'];o=t-H
assert len(o)==43800 and max(t)<END and np.all(o%H==0) and np.all(np.diff(o)>0)
F=read([Path(sys.argv[2])],'fundingRate',False);ft=sorted(F)
V=np.column_stack([d[k] for k in ('min15','min5','only_h1')])
s=B>p;opp=(V>p[:,None])!=s[:,None];cnt=opp.sum(1)
alt=V[np.arange(len(o)),np.argmax(opp,axis=1)]
ev=[event(k,ft,F) if k>=1577836800 else None for k in o]
ok=np.array([v is not None for v in ev]);e=np.array([v if v is not None else (0,0,0,0,0) for v in ev])
use=ok&(cnt>0);tr=use&(t<MID)
a={'mask':np.zeros(len(s),int),'age':(e[:,0]>5).astype(int),'rate':np.sign(e[:,2]).astype(int),'lag':np.sign(e[:,4]).astype(int)}
M={'CUT':B};tab={}; strengths={}
for name,extra in a.items():
    K=np.column_stack([s,cnt,extra])
    w=np.where(y,.5/sum(y[tr]),.5/sum(~y[tr]))
    sels=np.zeros(len(y),bool);nb=[];supported=[]
    for k in np.unique(K[tr],axis=0):
        m=np.all(K==k,axis=1);train=tr&m;n=sum(train);r=s!=y
        prec=w[train&r].sum()/w[train].sum()
        if n>=30:supported.append(float(prec))
        if n>=30 and prec>=.55:
            sels|=m&use;nb.append(dict(state=k.tolist(),train=int(n),precision=float(prec)))
    M[name]=np.where(sels,alt,B)
    tab[name]=nb;strengths[name]=dict(n_supported=len(supported),best=max(supported) if supported else None)
out={'n_train_candidates':int(sum(tr)),'source_pins':pins,'accepted_train_groups':tab,'train_support':strengths,'parts':{}}
for lo,hi in [(1609459200,1625097600),(1625097600,1640995200)]:
    m=(o>=lo)&(o<hi);Y=y[m];base_hit=s[m]==Y
    wt=np.where(Y,.5/sum(Y),.5/sum(~Y));g=np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,Q in M.items():
        w=Q[m];hit=(w>p[m])==Y;diff=hit.astype(int)-base_hit.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[k]=dict(ba=float(wt@hit),brier=float(np.square(w-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['parts'][lo]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),disagreements=int(sum(m&use)),
       oracle_limit=float(wt@(base_hit|use[m])),arms=R)
print(json.dumps(out,indent=2))
