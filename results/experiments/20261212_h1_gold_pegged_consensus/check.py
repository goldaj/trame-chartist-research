from pathlib import Path
import numpy as np
from contextlib import redirect_stdout
import io,sys

def evaluate(path,args,match,keys):
    raw=Path(path).read_text()
    key='def score(t,y,prior,pred):'
    assert raw.count(key)==1
    add=key+'\n    CAPTURE.append((np.array(t),np.array(y),np.array(prior),np.array(pred)))\n'
    gl=dict(__name__='__main__',__file__=str(path),CAPTURE=[])
    argv=sys.argv
    try:
        sys.argv=[path,*args]
        with redirect_stdout(io.StringIO()):
            exec(compile(raw.replace(key,add),path,'exec'),gl)
    finally:
        sys.argv=argv
    q=gl['CAPTURE']
    assert len(q)==2 and len(q[0][0])==8759 and len(q[1][0])==match
    t,y,p,Q=q[0]
    assert len(Q)==keys
    return t,y,p,Q,np.isin(t,q[1][0])
def main():
    g=evaluate('../tmp-h1-gold-comp/check.py',['../rate-treasury-pre2022','gold803/source','../tmp-world-nominal-alias'],8701,8)
    u=evaluate('../tmp-h1-usdt-ref/check.py',[],8759,6)
    c=evaluate('../tmp-h1-arcaclock/check.py',[],8742,5)
    for z in (u,c):
        for j in (0,1,2):np.testing.assert_array_equal(g[j],z[j])
        np.testing.assert_array_equal(g[3][0],z[3][0])
    t,y,p=g[:3]
    assert t.max()<1640995200 and np.all(np.diff(t)==3600)
    base=g[3][0]>p
    prim=np.stack([g[3][4]>p,u[3][3]>p,c[3][2]>p])
    late=np.stack([g[3][5]>p,u[3][5]>p,c[3][4]>p])
    common=g[4]&u[4]&c[4]
    validate(t,y,base,prim,late,common)
def validate(t,y,b,prim,late,common):
    for k in (common,np.ones(len(y),bool)):
        t0,y0,kb=t[k],y[k],b[k]
        correct=kb==y0
        w=np.where(y0,.5/y0.sum(),.5/(~y0).sum())
        _,ix=np.unique(((t0-3600)//86400+3)//7,return_inverse=True)
        cnt=np.stack([np.bincount(ix,weights=~y0),np.bincount(ix,weights=y0)],1)
        draws=np.random.default_rng(20261212).integers(len(cnt),size=(2000,len(cnt)))
        den=cnt[draws].sum(1)
        ok=(den>0).all(1);draws=draws[ok];den=den[ok]
        print('n',len(t0),'base',100*float(w@correct))
        for name,a,n in [('vote',prim,2),('lag',late,2),('unanim',prim,3),('oracle',prim,1)]:
            v=(np.sum(a[:,k]!=kb,axis=0)>=n)&common[k]
            if name=='oracle':v&=~correct
            c=(kb^v)==y0
            d=c.astype(int)-correct.astype(int)
            m=np.stack([np.bincount(ix,weights=d*(~y0)),np.bincount(ix,weights=d*y0)],1)
            ci=100*np.quantile((m[draws].sum(1)/den).mean(1),[.025,.975])
            print(name,int(sum(d==1)),int(sum(d==-1)),100*float(w@c),ci)
if __name__=='__main__':main()
