import sys,hashlib
from pathlib import Path
import numpy as np,json
args=sys.argv.copy()
def read(path,h,args0,depth=False):
    q=Path(path).read_bytes()
    assert hashlib.sha256(q).hexdigest()==h
    sys.argv=args0.copy();s=q.decode()
    if depth:s=s.split('\ns=a0[a0.index("out=',1)[0]
    else:s=s.replace("exec(compile(a,sys.argv[3],'exec'))","exec(compile(a.split(\"out={'n_train'\",1)[0],sys.argv[3],'exec'))")
    d={};exec(compile(s,path,'exec'),d);return d
V=read(args[5],'1b823b61b77880f109ff794020e852b34ae97f3fb69b5bd4426b295cf7fbb568',args[:5],True)
F=read(args[6],'29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6',args[:4])
A=read(args[7],'b5e2dc7d1fa6199751be6fcf13fc0d9b09bfcb71860ac6c34ed63e56e09e2beb',args[:4])
for v in (F,A):
    for k in ('t','o','y','p','base'):np.testing.assert_equal(V[k],v[k])
    for q in v['arms'].values():assert np.array_equal(q[~v['ok']],v['base'][~v['ok']])
def audit(Y,B,M,R,Q):
    a=B==Y;g=(M==Y[:,None]).any(1)|a;c=R==Y
    w=np.where(Y,.5/sum(Y),.5/sum(~Y));assert abs(w.sum()-1)<1e-12
    h=(Q==Y[:,None]).any(1);u=h&~g&~c
    return dict(base=float(w[a].sum()),old_oracle=float(w[g].sum()),add_returns=float(w[g|c].sum()),
        oracle_grammar=float(w[g|h].sum()),all_oracle=float(w[g|h|c].sum()),
        unique_beyond_returns=int(sum(u)),unique_beyond_returns_pp=float(100*w[u].sum()),
        grammar_only_vs_menu=int(sum(h&~g)),menu_only_vs_grammar=int(sum(g&~a&~h)),
        unique_decisions_full=int(len(np.unique(np.c_[M,R,Q].T,axis=0))),
        individual=[dict(fix=int(sum((j==Y)&~a)),harm=int(sum((j!=Y)&a))) for j in Q.T])
y=np.array([0,1,1,0],bool);b=~y
q=audit(y,b,b[:,None],np.array([False,False,False,True]),y[:,None])
assert q['old_oracle']==0 and q['all_oracle']==1 and q['unique_beyond_returns']==3
O={}
for yr in (2020,2021):
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    dec=lambda z:z[m]>p
    O[yr]=audit(y,dec(V['base']),np.stack([dec(v) for v in V['arms'].values()],axis=1),dec(A['arms']['returns']),np.stack([dec(z['arms'][k]) for z,k in [(F,'fifo'),(F,'lifo'),(A,'activity'),(A,'hybrid')]],axis=1))
print(json.dumps(O,indent=2))
