import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc"
s=raw.decode()
for x,y in [
 ("range(t-H-35*300,t-H+1,300)","range(t-35*300,t+1,300)"),
 ("keys[-1]==t-H","keys[-1]==t"),("t0=36*300+H","t0=36*300"),
 ("{**z,t0:(120,121,99,110)}","{**z,t0+300:(120,121,99,110)}"),
 ("def words(A):","def phase(v): return np.flatnonzero(v>=v.max()*(1-.0005)).mean()/11\ndef low_phase(v): return np.flatnonzero(v<=v.min()*(1+.0005)).mean()/11\ndef words(A):"),
 ("np.array([np.log(max(h[:6])/min(l[:6])),np.log(max(h[6:])/min(l[6:]))])","np.array([phase(h),low_phase(l)])"),
 ("np.array([np.argmax(np.roll(h,4)),np.argmin(np.roll(l,4))])/11","np.array([phase(np.roll(h,4)),low_phase(np.roll(l,4))])"),
 ("def token(t,b):","C=r.copy();C[:,1]=101; C[[1,8],1]=102; D=C.copy();D[8,1]+=0.01\nassert words(C)[1][0]!=words(D)[1][0]\nnp.testing.assert_equal(words(C)[2],words(D)[2])\ndef token(t,b):")]:
    assert x in s,x
    s=s.replace(x,y)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf.getvalue())
for y in out['years'].values():
    old=y['scores'];assert set(old)=={'CUT','ohlc','dates','halves','matched'}
    y['scores']={ {'halves':'soft','matched':'rotsoft'}.get(k,k):v for k,v in old.items() }
print(json.dumps(out,indent=2))
