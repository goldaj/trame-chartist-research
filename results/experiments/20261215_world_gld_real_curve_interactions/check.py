from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="ee30643cbae7e41a9a011bc0d275b4c2d730148160240ae40726ca37554e4587"
assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()=="54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"
assert hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()=="9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c"
s=src.read_text().split('def level(i):')[0]
s=s.replace("i0>=6","i0>=10").replace("maximum(i0,6)","maximum(i0,10)")
s+='''
def macro(i):
    return np.c_[V[i,1],V[i,1]-V[i-1,1],V[i,1]-V[i-5,1],V[i,2]-V[i,0]]
def interact(i):
    A=macro(i);return np.c_[A[:,1]*np.sign(U[:,0]),A[:,2]*np.sign(U[:,0]),A[:,2]*np.sign(A[:,3])]
P=macro(ix);f=interact(ix);w=interact(ix-5)
assert np.all(day[ix[good]-5]<day[ix[good]])
for k in np.flatnonzero(good)[::53]:
    n=np.searchsorted(day,o[k],side='left')
    assert n==ix[k]+1 and day[n-1]<o[k]
    np.testing.assert_equal(macro(np.array([n-1]))[0],P[k])
tr=good&(o>=np.datetime64('2012'))&(t<np.datetime64('2016'))
M0=dict(base=fit(U,tr),linear=fit(np.c_[U,P],tr),interaction=fit(np.c_[U,P,f],tr),delay=fit(np.c_[U,P,w],tr))
out={}
for lbl,lo,hi in [('2016-18','2016','2019'),('2019-20','2019','2021')]:
    m=good&(o>=np.datetime64(lo))&(t<np.datetime64(hi))
    out[lbl]={k:score(m,v,M0['base']>.5) for k,v in M0.items()}
    for k,target in [('linear','contrast_linear'),('delay','contrast_delay')]:
        out[lbl][target]=score(m,M0['interaction'],M0[k]>.5)
print(json.dumps(dict(gld_pre2022_sha=hashlib.sha256(gs.read_bytes()).hexdigest(),rates_sha=hashlib.sha256(rs.read_bytes()).hexdigest(),train=int(sum(tr)),results=out),indent=2))
'''
exec(compile(s,str(src),'exec'))
