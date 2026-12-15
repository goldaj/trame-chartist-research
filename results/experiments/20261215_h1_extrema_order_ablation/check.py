import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc"
s=raw.decode()
for x,y in [
("range(t-H-35*300,t-H+1,300)","range(t-35*300,t+1,300)"),
("keys[-1]==t-H","keys[-1]==t"),("t0=36*300+H","t0=36*300"),
("{**z,t0:(120,121,99,110)}","{**z,t0+300:(120,121,99,110)}"),
("def words(A):","""def possible(v,eps):
    past=np.r_[-np.inf,np.maximum.accumulate(v)[:-1]]
    future=np.r_[np.maximum.accumulate(v[::-1])[::-1][1:],-np.inf]
    return np.flatnonzero((v+eps>past-eps)&(v+eps>=future-eps))
def order(h,l,eps):
    u=possible(h,eps);d=possible(-l,eps)
    return [int(u[-1]<d[0])-int(d[-1]<u[0])]
assert order(np.arange(12.0),np.arange(12.0),.1)[0]==-1
assert order(np.ones(12),np.ones(12),.1)[0]==0
def words(A):"""),
("np.array([np.log(max(h[:6])/min(l[:6])),np.log(max(h[6:])/min(l[6:]))])","np.asarray(order(h,l,o[0]*.0001))"),
("np.array([np.argmax(np.roll(h,4)),np.argmin(np.roll(l,4))])/11","np.asarray(order(np.roll(h,4),np.roll(l,4),o[0]*.0001))"),
("np.zeros(27)","np.zeros(18)"),("range(15,21)","range(12,15)"),("range(21,27)","range(15,18)"),("('dates',range(15))","('dates',range(12))"),("np.array([np.argmax(h),np.argmin(l)])/11","np.array([np.sign(np.argmin(l)-np.argmax(h))])")]:
    assert x in s,x
    s=s.replace(x,y)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf.getvalue())
for yr in (2020,2021):
    m=(years==yr)&ok
    vv=X[m,12:15];ex=X[m,9:12];assert np.all((vv==ex)|(vv==0))
    assert np.isin(vv,[-1,0,1]).all()
    q=out['years'][str(yr)]
    q['certified_hours_by_slot']=(vv!=0).sum(axis=0).tolist()
    q['uncertified_all']=int(sum((vv==0).all(1)))
    q['exact_slots_disagree']=int(sum((vv!=ex).any(1)))
    a0=q['scores'];assert set(a0)=={'CUT','ohlc','dates','halves','matched'}
    q['scores']={{'halves':'certified','dates':'no_certificate','matched':'rotation'}.get(k,k):v for k,v in a0.items()}
print(json.dumps(out,indent=2))
