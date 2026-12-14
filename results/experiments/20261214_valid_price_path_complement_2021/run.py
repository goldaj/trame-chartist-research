import sys,json,hashlib
from pathlib import Path
import numpy as np
ARGS=sys.argv[:]; ROOT=Path(ARGS[1]);REG,MAP=ARGS[2:4];EXTRA=ARGS[4]
def get(path,sha):
 p=Path(path);assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
 return p.read_text()
def execute(code,args):
 old=sys.argv;sys.argv=args
 scope={}
 try:exec(compile(code,args[0],'exec'),scope)
 finally:sys.argv=old
 return scope
ha=get(ARGS[5],'fe7b187db31a14e36263a23176c2be4f27c4c60fd255dcb460dc928eea430bc7')
ha=ha.replace('pp[S]=expit(lp[S]+x[S]@fit.x)','pp[S|A]=expit(lp[S|A]+x[S|A]@fit.x)').replace('pp[~S],p[~S]','pp[~(S|A)],p[~(S|A)]')
H=execute(ha[:ha.index('print(json.dumps(out))')],['h1',str(ROOT/'exotic54/private_predictions.npz'),str(ROOT/'input')])
da=get(ARGS[6],'f7f36ec4585a123ea95c2d148c875a863b3016f32b3dd770e55632426445db13')
D=execute(da[:da.index('print(json.dumps(out))')],['d1',str(ROOT),EXTRA])
# The D1 check for identity uses the originally paired TRAIN dates.
Aday=D['I'][D['m']];C=D['S'][D['m']];Y=D['Ytrain']
fit=D['iid']
q_btc=fit(C[Y,:,0],C[:,:,0],3)>fit(C[~Y,:,0],C[:,:,0],3)
q_both=sum(fit(C[Y,:,j],C[:,:,j],3) for j in (0,1))>sum(fit(C[~Y,:,j],C[:,:,j],3) for j in (0,1))
pred={}
for k,v,u in [('chain',D['chain'],q_both),('btc',D['btc'],q_btc)]:
 X=D['cut'].copy();X[D['ev']]=v;X[Aday]=u;pred[k]=X
sig=get(ARGS[7],'fbd8fbdbc3738d4a2cef330ed1d4a076245761525dd21861d6c25b2f9aee0d8f')
a=sig.index(' W=q!=y;');b=sig.index('def ba(',a)
new=""" learn=((t<1609459200)&(O>=1577836800)&H['A']) if h=='H' else np.isin(np.arange(len(t)),Aday)
 E=O>=1609459200
 assert np.array_equal(t,H['t'] if h=='H' else D['t'])
 assert sum(E)==(8759 if h=='H' else 364)
 native=[q,*[q^v for v in M.values()]]
 known={np.packbits(v[learn]).tobytes() for v in native}
 known|={np.packbits(~v[learn]).tobytes() for v in native}
 c=np.bincount(y[E].astype(int),minlength=2);wt=.5/c[y.astype(int)]
 W=(q!=y);miss=W&E&(n==0);ref=ba(q[E],y[E]);cap=ref+float(sum(wt[W&E&(n>0)]))
 arms=[('price_order',H['decisions']['first']),('reverse',H['decisions']['reverse_rank'])] if h=='H' else list(pred.items())
 out=dict(train_checks=int(sum(learn)),monitor=int(sum(E)),reference=ref,oracle=cap,unanimous_errors=int(sum(miss)),arms={}); cover=[]
 for name,v in arms:
    new=v[learn].min()!=v[learn].max() and np.packbits(v[learn]).tobytes() not in known
    d=(v!=q)&E;u=d&miss if new else np.zeros(len(t),dtype=bool)
    cover.append(u)
    out['arms'][name]=dict(identity_check=bool(new),ba=ba(v[E],y[E]),repairs=int(sum(d&W)),harms=int(sum(d&~W)),new_unique=int(sum(u)),new_weighted=float(sum(wt[u])))
 u=cover[0]&~cover[1];out['primary_only']=dict(n=int(sum(u)),weighted=float(sum(wt[u])))
 return out
"""
old=sys.argv;sys.argv=['atlas',str(ROOT),REG,MAP]
try:exec(compile(sig[:a]+new+sig[b:],'atlas','exec'))
finally:sys.argv=old
