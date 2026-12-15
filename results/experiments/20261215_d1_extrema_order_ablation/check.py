import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="7243038d60f89d2c95cad4860c87554c4f74a832456871e4166fcf397f076a5f"
s=raw.decode()
for x,y in [
("    halves=np.column_stack([np.log(h[:,i:i+12].max(1)/l[:,i:i+12].min(1)) for i in [0,12]])", """    def bounds(v):
        before=np.c_[np.full(len(v),-np.inf),np.maximum.accumulate(v,1)[:,:-1]]
        after=np.c_[np.maximum.accumulate(v[:,::-1],1)[:,::-1][:,1:],np.full(len(v),-np.inf)]
        e=.0001*first
        ok=(v+e>before-e)&(v+e>=after-e)
        assert np.all(ok.sum(1)>0)
        return ok.argmax(1),23-ok[:,::-1].argmax(1)
    def phase(h,l):
        a,b=bounds(h);c,d=bounds(-l)
        sign=(b<c).astype(int)-(d<a).astype(int)
        return sign[:,None]
    halves=phase(h,l)"""),
("    shifted=np.c_[np.roll(h,8,axis=1).argmax(1),np.roll(l,8,axis=1).argmin(1)]/23","    shifted=phase(np.roll(h,8,axis=1),np.roll(l,8,axis=1))"),
('"dates","halves","rotated"','"order","certified","rotation"'),
("    f=Path(", """    assert glyph(P)[2][0,-1]==1
    V=np.ones((1,24,5))*100
    assert glyph(V)[2][0,-1]==0
    f=Path("""),
("adjusted=int(adj.sum()),scores=scores","adjusted=int(adj.sum()),certified=int(np.count_nonzero(obs[2][:,-1])),scores=scores")]:
    assert x in s,x
    s=s.replace(x,y)
s=s.replace("times=np.c_[h.argmax(1),l.argmin(1)]/23","times=np.sign(l.argmin(1)-h.argmax(1))[:,None]").replace("    obs=glyph(a)","    obs=glyph(a)\n    C=obs[2][:,-1]; E=obs[1][:,-1]; assert np.all((C==E)|(C==0))")
exec(compile(s,str(src),'exec'))
