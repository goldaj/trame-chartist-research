from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def coefs(r):
    u=np.maximum(np.abs(r).sum(1),1e-12)
    return np.concatenate([np.diff(r.reshape(len(r),2**k,2,12//(2**k)).sum(3)[:,:,::-1],axis=2)[:,:,0]/u[:,None]
        for k in range(3)],axis=1)
def grams(a):
    r=np.log(a[:,:,3]/a[:,:,0])
    f=np.c_[np.log(a[:,-1,3]/a[:,0,0]),np.log(a[:,:,1].max(1)/a[:,:,2].min(1)),r.std(1),np.abs(r).sum(1)]
    c=coefs(r);d=coefs(np.roll(r,6,axis=1))
    e=np.sign(c[:,[0,0,1,1,2,2]]*c[:,1:])
    return {'common':f,'signed':np.c_[f,c],'unsigned':np.c_[f,abs(c)],'shifted':np.c_[f,d],
            'tree':np.c_[f,c,e],'tree_control':np.c_[f,c,abs(e)]}

def main():
    a=np.arange(24)[None,:]-12
    b=a[:,::-1];f=coefs(a);g=coefs(b)
    assert np.any(f!=g)
    np.testing.assert_allclose((f*f).sum(1),(g*g).sum(1),atol=1e-15)
'''+s[b:]
s=s.replace('x[:,3],o','x,o').replace('x[:j,3],o','x[:j],o').replace('x[:j-1,3],o','x[:j-1],o')
s=s.replace('F=grams(np.log(A))','F=grams(A)')
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_shift=ci(h,M['shifted']),ci_plain_sign=ci(h,M['signed']),ci_tree_control=ci(h,M['tree_control'])")
s=s.replace("different_common=int(sum(h!=M['common'])),", "different_common=int(sum(h!=M['common'])),different_signed=int(sum(h!=M['signed'])),max_delta_signed=float(np.max(abs(w[m]-P['signed'][m]))),")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))",
        "different_phases=int(sum(np.any(abs(F['signed'][E,4:]-F['shifted'][E,4:])>1e-12,axis=1)))")
exec(compile(s,str(src),'exec'))
