import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="7243038d60f89d2c95cad4860c87554c4f74a832456871e4166fcf397f076a5f"
s=raw.decode()
for x,y in [
("    halves=np.column_stack([np.log(h[:,i:i+12].max(1)/l[:,i:i+12].min(1)) for i in [0,12]])", """    def phase(h,l):
        a=h>=h.max(1,keepdims=True)*.9995
        b=l<=l.min(1,keepdims=True)*1.0005
        j=np.arange(24)/23
        return np.c_[(a@j)/a.sum(1),(b@j)/b.sum(1)]
    halves=phase(h,l)"""),
("    shifted=np.c_[np.roll(h,8,axis=1).argmax(1),np.roll(l,8,axis=1).argmin(1)]/23","    shifted=phase(np.roll(h,8,axis=1),np.roll(l,8,axis=1))"),
('"dates","halves","rotated"','"dates","soft","rotsoft"'),
("    f=Path(", """    U=P.copy();U[:,[2,17],1]=102
    W=U.copy();W[:,17,1]+=0.01
    assert glyph(U)[1][0,-2]!=glyph(W)[1][0,-2]
    np.testing.assert_equal(glyph(U)[2][0,-2:],glyph(W)[2][0,-2:])
    f=Path(""")]:
    assert x in s,x
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))
