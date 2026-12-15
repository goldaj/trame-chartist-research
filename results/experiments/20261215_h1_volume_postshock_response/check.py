from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def tokens(v,c,body):
    I=np.arange(12,22)
    v0=np.median(v[:,I[:,None]+np.arange(-12,0)],axis=2)
    shock=(v0>0)&(v[:,I]>=2*v0)
    n=shock.sum(1)
    r=np.diff(c,axis=1,prepend=c[:,:1]);mu=np.abs(r[:,1:]).mean(1)
    s=np.sign(body[:,I]);nn=np.maximum(n,1)
    pos=np.where(n>0,(shock*(s>0)).sum(1)/nn,.5)
    def rate(j,k):
        return (shock*s*(r[:,I+j]+r[:,I+k])).sum(1)/nn/np.maximum(mu,1e-12)
    return np.c_[n>0,n/10,np.max(shock*(I+1),axis=1)/24,mu],np.c_[pos,rate(1,2)],np.c_[pos,rate(-4,-3)]

def grams(A):
    a=np.log(A[:,:,3]);v=A[:,:,4];body=np.log(A[:,:,3]/A[:,:,0])
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(np.diff(a,axis=1)).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
    h,u,z=tokens(v,a,body);f=np.c_[f,h]
    return dict(common=f,post=np.c_[f,u],pre=np.c_[f,z])

def main():
    v=np.ones((1,24));v[0,14]=3
    r=np.zeros((1,24));r[0,[10,11,15,16]]=[-1,-1,1,1]
    h,a,b=tokens(v,np.cumsum(r,axis=1),np.ones((1,24)))
    assert h[0,1]==.1 and a[0,0]==b[0,0]==1 and a[0,1]>0>b[0,1]
'''+s[b:]
s=s.replace('x[:,3],o','x,o').replace('x[:j,3],o','x[:j],o').replace('x[:j-1,3],o','x[:j-1],o')
s=s.replace('F=grams(np.log(A))','F=grams(A)')
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_pre=ci(h,M['pre'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","active_shock=int(sum(F['common'][E,5]>0)),changed_response=int(sum(np.any(F['post'][E,-2:]!=F['pre'][E,-2:],1)))")
exec(compile(s,str(src),'exec'))
