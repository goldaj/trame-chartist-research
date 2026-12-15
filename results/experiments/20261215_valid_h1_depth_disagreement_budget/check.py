import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(5)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='1b823b61b77880f109ff794020e852b34ae97f3fb69b5bd4426b295cf7fbb568'
exec(compile(src.decode().split('\ns=a0[a0.index("out=',1)[0],"depth/pinned","exec"))
def budgets(y,b,Q):
    _,idx=np.unique(Q.T,axis=0,return_index=True);Q=Q[:,sorted(idx)]
    C=np.sum(Q!=b[:,None],axis=1);correct=b==y
    w=np.where(y,.5/sum(y),.5/sum(~y));assert abs(w.sum()-1)<1e-12
    a=float(w[correct].sum());out={}
    need=.60-a
    for k in (1,2,3,5):
        h=C>=k;fix=h&~correct;harm=h&correct
        F=float(w[fix].sum());G=float(w[harm].sum());V=a+F-G;U=a+F
        assert V<=U+1e-12
        out[k]=dict(eligible=int(h.sum()),fix=int(fix.sum()),harm=int(harm.sum()),oracle=U,flip_rule=V,weight_needed_of_possible=need/F if F>0 else None)
    return dict(base=a,unique=Q.shape[1],quorum=out)
Y=np.array([0,1,1,0],bool);B=np.array([0,0,1,1],bool);S=np.stack([Y,Y],axis=1)
assert budgets(Y,B,S)['quorum'][1]['oracle']==1 and budgets(Y,B,S)['unique']==1
O={}
for yr in (2020,2021):
    m=years==yr;p0=p[m];y0=y[m]
    S=np.stack([a[m]>p0 for k,a in arms.items() if k!='CUT'],axis=1)
    O[yr]=dict(n=int(sum(m)),**budgets(y0,base[m]>p0,S))
print(json.dumps(O,indent=2))
