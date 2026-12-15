import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc"
s=raw.decode()
for x,y in [
("range(t-H-35*300,t-H+1,300)","range(t-35*300,t+1,300)"),
("keys[-1]==t-H","keys[-1]==t"),("t0=36*300+H","t0=36*300"),
("{**z,t0:(120,121,99,110)}","{**z,t0+300:(120,121,99,110)}"),
("def words(A):","""def path_orders(o,c):
    x=np.r_[0,np.cumsum(np.log(c/o))]
    a=x[:11]
    exact=int(np.sign(x.argmin()-x.argmax()))
    early=int(np.sign(a.argmin()-a.argmax()))
    t=.0038810591014100102
    known=(early>0 and a[-1]+2*t<=a.max()) or (early<0 and a[-1]-2*t>=a.min())
    return exact,early,early if known else 0
assert path_orders(np.ones(12),np.ones(12))==(0,0,0)
def words(A):"""),
("    simple=np.log","    fin,pre,cert=path_orders(o,c)\n    simple=np.log"),
("np.array([np.log(max(h[:6])/min(l[:6])),np.log(max(h[6:])/min(l[6:]))])","np.array([cert])"),
("np.array([np.argmax(np.roll(h,4)),np.argmin(np.roll(l,4))])/11","np.array([fin])"),
("assert np.any(A[1]!=B[1])","assert r[:,1].argmax()!=r[::-1,1].argmax()"),
("np.zeros(27)","np.zeros(18)"),("range(15,21)","range(12,15)"),("range(21,27)","range(15,18)"),("('dates',range(15))","('dates',range(12))"),("np.array([np.argmax(h),np.argmin(l)])/11","np.array([pre])")]:
    assert x in s,x
    s=s.replace(x,y)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf.getvalue())
for yr in (2020,2021):
    m=(years==yr)&ok
    vv=X[m,12:15];ex=X[m,15:18]; naive=X[m,9:12]; assert np.all((vv==naive)|(vv==0))
    assert np.isin(vv,[-1,0,1]).all()
    q=out['years'][str(yr)]
    q['certified_hours_by_slot']=(vv!=0).sum(axis=0).tolist()
    q['uncertified_all']=int(sum((vv==0).all(1)))
    q['wrong_cert_by_slot']=((vv!=0)&(vv!=ex)).sum(axis=0).tolist()
    q['wrong_naive_by_slot']=(naive!=ex).sum(axis=0).tolist()
    a0=q['scores'];assert set(a0)=={'CUT','ohlc','dates','halves','matched'}
    q['scores']={{'halves':'certified','dates':'prefix10','matched':'final12'}.get(k,k):v for k,v in a0.items()}
print(json.dumps(out,indent=2))
