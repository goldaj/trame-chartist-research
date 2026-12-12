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
    assert len(q)==2 and len(q[0][0])==365 and len(q[1][0])==match
    t,y,p,Q=q[0]
    assert len(Q)==keys
    return t,y,p,Q,np.isin(t,q[1][0])
def main():
    g=evaluate('../tmp-d1-gold-comp/check.py',['../rate-treasury-pre2022','gold803/source','../tmp-world-nominal-alias'],350,8)
    u=evaluate('../tmp-d1-usdt-ref/check.py',[],365,6)
    c=evaluate('../tmp-d1-arcaclock/check.py',[],350,5)
    for z in (u,c):
        for j in (0,1,2):np.testing.assert_array_equal(g[j],z[j])
        np.testing.assert_array_equal(g[3][0],z[3][0])
    t,y,p=g[:3]
    assert t.max()<1640995200 and np.all(np.diff(t)==86400)
    base=g[3][0]>p
    prim=np.stack([g[3][4]>p,u[3][3]>p,c[3][2]>p])
    wider=np.concatenate([q[3][1:]>p for q in (g,u,c)])
    common=g[4]&u[4]&c[4]
    for k in (np.ones(len(t),bool),common):
        lab=y[k]; hit=base[k]==lab
        w=np.where(lab,.5/lab.sum(),.5/(~lab).sum())
        print('n',len(lab),'reference',100*float(w@hit))
        for a in (prim,wider):
            sw=a[:,k]!=base[k]
            fixed=sw&~hit
            union=np.any(fixed,axis=0)
            print('n arms',len(a),'switch',int(sw.any(0).sum()),'fixes',[(int(sum(union&(lab==j))),int(sum(sw.any(0)&(lab==j)))) for j in (0,1)],
                  'oracle BA',100*float(w@(hit|union)),
                  'unique by arm',list((fixed&(fixed.sum(0)==1)).sum(1)))
if __name__=='__main__':main()
