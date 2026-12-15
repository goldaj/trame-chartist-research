import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="7243038d60f89d2c95cad4860c87554c4f74a832456871e4166fcf397f076a5f"
s=raw.decode()
i=s.index('    times=');j=s.index('\ndef past(',i)
s=s[:i]+'''    X=np.c_[np.zeros(len(o)),np.cumsum(np.log(c/o),axis=1)]
    P=X[:,:23];z=P[:,-1];early=np.sign(P.argmin(1)-P.argmax(1))
    final=np.sign(X.argmin(1)-X.argmax(1))
    step=.020098362052594815
    cert=((early>0)&(z+2*step<=P.max(1)))|((early<0)&(z-2*step>=P.min(1)))
    return [core,np.c_[core,early],np.c_[core,early*cert],np.c_[core,final]]

'''+s[j:]
for x,y in [
("    assert np.any(glyph(P)[1]!=glyph(Q)[1])","    assert np.all(glyph(P)[2][:,-1]==0)"),
('"dates","halves","rotated"','"prefix","cert","final"'),
("adjusted=int(adj.sum()),scores=scores","adjusted=int(adj.sum()),certified=int(np.count_nonzero(obs[2][:,-1])),wrong_filtered=int(sum((obs[2][:,-1]!=0)&(obs[2][:,-1]!=obs[3][:,-1]))),wrong_naive=int(sum(obs[1][:,-1]!=obs[3][:,-1])),scores=scores")]:
    assert x in s,x
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))
