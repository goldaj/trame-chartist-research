import sys,hashlib,io,contextlib,json,builtins
from pathlib import Path
import numpy as np
from scipy.special import logit
p=Path(sys.argv.pop(1));raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="ae0eb3d331c9976e66c8c9630db8c09d30bac66193f0be8b359441a297ff37b2"
def capture(s,f,m):
    mark='    hits=(pred>p[:,None])==y[:,None];'
    if isinstance(s,str) and mark in s and s.startswith("from pathlib import Path\nfrom hashlib import sha256"):
        s=s.replace(mark,"    globals()['bundle']=(origin,y,p,q,obs,pred,mo)\n"+mark)
    return builtins.compile(s,f,m)
z={'compile':capture,'__name__':'__main__'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(builtins.compile(raw.decode(),str(p),'exec'),z)
o,y,p,b,obs,P,mo=z['bundle']; year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
a=P[:,2]>p; q=P[:,3]>p; d=a!=q; cl=(a==y); prim=b>p
rv=(obs[1][:,-2]!=obs[2][:,-2]);assert rv.sum()==3
margin=np.abs(logit(P[:,2])-logit(p));thr=np.median(margin[year<2019]);Q=mo.astype(int)//3
O={};rng=np.random.default_rng(20261215)
for label,m in [('all',np.ones(len(y),bool)),('2020',year==2020),('2021',year==2021)]:
    A=a[m];D=d[m];Y=y[m];cl0=cl[m];w=np.where(Y,.5/Y.sum(),.5/(~Y).sum())
    g=[np.flatnonzero((Q[m]==k)&(A==s)&((margin[m]>thr)==h)) for k in np.unique(Q[m]) for s in (False,True) for h in (False,True)]
    assert sum(map(len,g))==len(Y)
    def score(p0):
        z=cl0^p0
        return float(w@z),int(sum(z&~cl0)),int(sum(~z&cl0))
    scores=[]
    for _ in range(128):
        p0=np.zeros(len(Y),bool)
        for i in g:
            if len(i):p0[i]=np.roll(D[i],rng.integers(len(i)));assert sum(p0[i])==sum(D[i])
        scores.append(score(p0)[0])
    now=score(D)
    O[label]=dict(n=len(Y),baseline=float(w@cl0),TWIN=float(w@(prim[m]==Y)),dual=now,word_delta=int(rv[m].sum()),dual_changes=int(D.sum()),on_word_delta=int(sum(rv[m]&D)),placebo_med=float(np.median(scores)),as_good=int(sum(np.array(scores)>=now[0]-1e-12)))
assert abs(O['all']['dual'][0]-.5470712672973166)<1e-12
print(json.dumps(O,indent=2))
