import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc"
s=raw.decode()
for x,y in [
("29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6","ab1c7ea09981808489ed82b9b3abd3767add7e7e870a958f70eebb0ac2865b2f"),
("range(t-H-35*300,t-H+1,300)","range(t-35*300,t+1,300)"),
("keys[-1]==t-H","keys[-1]==t"),("t0=36*300+H","t0=36*300"),
("{**z,t0:(120,121,99,110)}","{**z,t0+300:(120,121,99,110)}"),
("    times=np.array([np.argmax(h),np.argmin(l)])/11","""    r=np.log(c/o)
    def ratio(seq):
        Z=seq.reshape(2,6)
        S=np.abs(Z).sum(1)
        return np.divide(np.maximum(Z,0).sum(1),S,out=np.full(2,.5),where=S>0)
    times=r.reshape(2,6).sum(1)"""),
("np.array([np.log(max(h[:6])/min(l[:6])),np.log(max(h[6:])/min(l[6:]))])","ratio(r)"),
("np.array([np.argmax(np.roll(h,4)),np.argmin(np.roll(l,4))])/11","ratio(np.roll(r,3))"),
("assert np.any(A[1]!=B[1])","np.testing.assert_equal(A[2],np.array([.5,.5]))")]:
    assert x in s,x
    s=s.replace(x,y)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf.getvalue())
for yr in (2020,2021):
    q=out['years'][str(yr)]
    a0=q['scores'];assert set(a0)=={'CUT','ohlc','dates','halves','matched'}
    q['scores']={{'halves':'activity','dates':'body','matched':'rotation'}.get(k,k):v for k,v in a0.items()}
print(json.dumps(out,indent=2))
