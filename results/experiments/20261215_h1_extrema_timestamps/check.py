import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6'
s=raw.decode()
s=s.replace("['datetime_utc','open','close']","['datetime_utc','open','high','low','close']").replace("O=x.open.to_numpy();C=x.close.to_numpy()","O=x.open.to_numpy();C=x.close.to_numpy();HI=x.high.to_numpy();LO=x.low.to_numpy()").replace("out[int(t[l])+300]=float(np.log(C[r-1]/O[l]))","out[int(t[l])+300]=(O[l],max(HI[l:r]),min(LO[l:r]),C[r-1])")
i=s.index('def parse(');j=s.index("\na=a[a.index",i)
s=s[:i]+"""
def words(A):
    o,h,l,c=A.T
    simple=np.log(np.array([max(h),min(l),c[-1]])/o[0])
    times=np.array([np.argmax(h),np.argmin(l)])/11
    halves=np.array([np.log(max(h[:6])/min(l[:6])),np.log(max(h[6:])/min(l[6:]))])
    rotated=np.array([np.argmax(np.roll(h,4)),np.argmin(np.roll(l,4))])/11
    return simple,times,halves,rotated
r=np.array([[100,100,100,100]]*12,float);r[0,1]=102;r[10,2]=98
A=words(r);B=words(r[::-1]);np.testing.assert_equal(A[0],B[0]);assert np.any(A[1]!=B[1])
def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    F=[words(q) for q in np.asarray([b[j] for j in keys]).reshape(3,12,4)]
    return np.concatenate([np.concatenate(z) for z in zip(*F)])
z={k*300:(100.,101.,99.,100.) for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:(120,121,99,110)}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
"""+s[j:]
s=s.replace("np.zeros(17)","np.zeros(27)").replace("('returns',[]),('lifo',range(4,8)),('fifo',range(8,12)),('matched',range(12,16))","('ohlc',range(9)),('dates',range(15)),('halves',[*range(9),*range(15,21)]),('matched',[*range(9),*range(21,27)])").replace("('lifo',range(4,8)),('fifo',range(8,12)),('matched',range(12,16))","('ohlc',range(9)),('dates',range(15)),('halves',[*range(9),*range(15,21)]),('matched',[*range(9),*range(21,27)])").replace("Z=X[:,[*range(4),*i]]","Z=X[:,i]").replace(",different_summary=int(sum(m&(X[:,16]>0)))","").replace("('lifo',","('ohlc',").replace('"different_summary"','"np.zeros(27)"')
target="exec(compile(a,sys.argv[3],'exec'))"
old='np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)'
new='np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)'
P="assert "+repr(old)+" in a; a=a.replace("+repr(old)+","+repr(new)+").replace('Z=X[:,[*range(4),*i]]','Z=X[:,i]').replace(\"('returns',[]),('ohlc'\",\"('ohlc'\"); "+target
s=s.replace(target,P)
exec(compile(s,str(src),'exec'))
