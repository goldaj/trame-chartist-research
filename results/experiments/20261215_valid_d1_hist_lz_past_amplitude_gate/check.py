from pathlib import Path
from hashlib import sha1
import numpy as np
import sys,json
b=Path(sys.argv[2]).read_bytes()
assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=="179236e3f78796cc1c838046fcaf366b5a44f593"
s=b.decode()
s=s.replace("    yy=y[test]; res={}; hit={}","    yy=y[test]; res={}; hit={}; votes={}")
s=s.replace("        hit[names]=hits","        hit[names]=hits\n        votes[names]=voted.copy()".replace("voted.copy()","direction.copy()"))
s=s.replace("    def score(names, probs, votes):","    def score(names, probs, direction):").replace("        hits=(votes==yy)","        hits=(direction==yy)")
s=s.replace("    return dict(n_possible",'''    ip,avail=ns['exact'](t,t[test]-h)
    avail=avail&ao[ip]
    TRACE[str(start)]=(t[test][avail],yy[avail],amp[ip][avail],{k:v[avail] for k,v in votes.items()})
    return dict(n_possible''')
s=s.replace("    print(json.dumps(out,indent=2))","    pass")
A={}
exec(s,{'__name__':'__main__','TRACE':A})
ta,ya,aa,va=A["2018"];tb,yb,ab,vb=A["2020"]
assert max(ta)<=min(tb)-86400 and max(tb)<1640995200
cut=va["TWIN"]; rt=vb["TWIN"]; outcomes=rt==yb
w=np.where(ya,50/ya.sum(),50/(~ya).sum())
amp=float(np.median(aa))
M=tb.astype('datetime64[s]').astype('datetime64[M]')
B=np.asarray([M==m for m in np.unique(M)],int)
J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
def ba(hit):return float(50*(hit[yb].mean()+hit[~yb].mean()))
def go(age):
    g=2*cut.astype(int)+((aa>amp) if age else 0)
    k=2*rt.astype(int)+((ab>amp) if age else 0)
    dec=rt.copy(); gates={}
    for state in np.unique(g):
        eligible=g==state
        candidates=[]
        for name in ('hist','forward'):
            flip=eligible&(cut!=va[name])
            gain=float((w*flip)@np.where(cut!=ya,1,-1))
            candidates.append((name,int(sum(flip)),gain))
        valid=sorted([x for x in candidates if x[1]>=35 and x[2]>0],key=lambda x:(-x[2],x[0]))
        if valid:dec[k==state]=vb[valid[0][0]][k==state]
        gates[int(state)]=dict(candidates=candidates,selected=valid[0][0] if valid else None)
    hit=dec==yb
    d=hit.astype(int)-outcomes
    xx=50*((B@(d*yb))[J].sum(1)/(B@yb)[J].sum(1)+(B@(d*~yb))[J].sum(1)/(B@~yb)[J].sum(1))
    fixed=hit&~outcomes; harm=~hit&outcomes
    return dict(score=ba(hit),changes=int(sum(dec!=rt)),fix=int(sum(fixed)),harm=int(sum(harm)),
                CI=np.quantile(xx,[.025,.975]).tolist(),oracle=ba(fixed|outcomes),gates=gates)
out=dict(n_train=len(ya),n_monitor=len(yb),TWIN=ba(outcomes),vote=go(False),prior_amp=go(True))
print(json.dumps(out,indent=2))
