import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='2b604839d5b3a930fcefd3cfa91c6c6e33dc21ddaa5b1abd1830188e1ac56d57'
s=raw.decode()
exec(compile(s[:s.index('def choices(')]+s[s.index('M=np.c_'):s.index('m=~warm')],str(src),'exec'))
from collections import Counter
T=M^b[:,None];words=T@(np.int64(1)<<np.arange(T.shape[1]));width=T.sum(1)
def past(z):
    C=Counter();L=0;R=[]
    for i,k in enumerate(z):
        while L<i and o[L]<o[i]-720*3600:
            C[z[L]]-=1;L+=1
        R.append(C[k])
        C[k]+=1
    return np.asarray(R)
c,d=past(words),past(width)
assert c[0]==0 and np.all(c<=d)
q=5000
assert np.array_equal(c[:q],past(np.r_[words[:q],words[q:]^31])[:q])
m=~warm
v=T.shape[1]
n=M.sum(1);Q=np.where(2*n==v,b,2*n>v)
A={'CUT':b,'vote':Q,'exact':np.where(c>=10,Q,b),'width':np.where(d>=10,Q,b)}
def stats(m):
    Y=y[m];B=b[m]==Y;w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    V=Q[m]==Y
    return dict(n=int(sum(m)),changes=int(sum(V!=B)),fix=int(sum(V&~B)),harm=int(sum(~V&B)),base=float(w@B),vote=float(w@V),oracle=float(w@(V|B)))
O={k:stats(j) for k,j in [('all',m),('unseen',m&(c==0)),('rare',m&(c>0)&(c<10)),('frequent',m&(c>=10))]}
Y=y[m];B=b[m]==Y
_,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
for k,z in A.items():
    h=z[m]==Y;di=h.astype(int)-B.astype(int)
    num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],1)
    O[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),fix=int(sum(di==1)),harm=int(sum(di==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
print(json.dumps(O,indent=2))
