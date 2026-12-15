from pathlib import Path
import sys,hashlib
source=Path(sys.argv[1])
assert hashlib.sha256(source.read_bytes()).hexdigest()=="2715a28f64fa8c8b47c35e7e3fa9297a6cfa5ddb2dd12f926b9f0f139df54f6f"
s=source.read_text()
a=s.index('def mark(');b=s.index('A={};previous')
s=s[:a]+'''def mark(x,b,carry):
    M=[0];s=0.;mult=0
    for i,r in enumerate(x,1):
        s+=abs(r)
        if s>=b:
            M.append(i)
            mult+=int(s//b)>1
            s=s%b if carry else 0
            if len(M)==9:break
    return M,mult
p=[.4,.4,.5,.9,4.1,.2]
for mode in (False,True):
    assert mark(p,1.,mode)[0][:len(mark(p[:-2],1.,mode)[0])]==mark(p[:-2],1.,mode)[0]
assert mark(p,1.,True)[1]>0 and len(set(mark(p,1.,True)[0]))==len(mark(p,1.,True)[0])
def token(B,R,previous):
    threshold=max(.0001,previous/8)
    d=np.diff(R)
    reset,_=mark(d,threshold,False)
    carry,mult=mark(d,threshold,True)
    if min(len(reset),len(carry))<3:return None
    P=np.r_[B[0][0],[x[3] for x in B]].astype(np.int64)
    def enc(J):
        a,b=P[np.asarray(J[:-1])],P[np.asarray(J[1:])]
        return hit_freq(tuple(((b*10000>=a*10001).astype(int)-(b*10000<=a*9999).astype(int)).tolist()))
    def grid(M):
        w=np.rint(np.linspace(0,M[-1],len(M))).astype(int)
        assert np.all(np.diff(w)>0) and w[-1]==M[-1] and len(w)==len(M)
        return w
    common=[R[-1]-R[0],np.log(max(t[1] for t in B)/min(t[2] for t in B)),sum(t[4] for t in B)/60,
            (len(reset)-1)/8,reset[-1]/60,(len(carry)-1)/8,carry[-1]/60]
    return np.r_[common,enc(reset),enc(carry),enc(grid(reset)),enc(grid(carry)),mult,int(reset!=carry)]
'''+s[b:]
s=s.replace('np.zeros(9)','np.zeros(17)')
s=s.replace('dict(common=X[:,:5],event=X[:,:7],swapped=np.c_[X[:,:5],X[:,7:9]])',
'''dict(common=X[:,:7],reset=X[:,:9],carry=np.c_[X[:,:7],X[:,9:11]],
                     reset_grid=np.c_[X[:,:7],X[:,11:13]],carry_grid=np.c_[X[:,:7],X[:,13:15]])''')
s=s.replace("W=(P['swapped'][m]>p[m])==yy","W=(P['carry_grid'][m]>p[m])==yy; W2=(P['reset'][m]>p[m])==yy")
s=s.replace('ci_swapped=ci(h,W)','ci_carry_grid=ci(h,W),ci_reset=ci(h,W2),different_reset=int(sum(h!=W2))')
s=s.replace('train=int(sum(tr)),scores=scores','train=int(sum(tr)),different_cut=int(sum(X[ev,16])),hours_with_multi=int(sum(X[ev,15]>0)),scores=scores')
exec(compile(s,str(source),'exec'))
