import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes();s=raw.decode()
exec(compile(s[:s.index('mask0=dict')],str(src),'exec'))
D={}
for lbl,m in [('all',np.ones(len(y),bool)),('2020',year==2020),('2021',year==2021)]:
    Y=y[m];B=b[m];Q=q[m];p0=p[m];base=(B>p0)==Y;h=(Q>p0)==Y
    ww=np.where(Y,.5/Y.sum(),.5/(~Y).sum());emit=v[m]
    fix=h&~base;n=int(sum(emit&(base!=h)))
    old=float(ww@base)
    un=np.sort(ww[fix&emit])[::-1]
    D[lbl]=dict(n=len(Y),emit=int(sum(emit)),budget=n,baseline=old,menu=old+float(ww@fix),
       emit_menu=old+float(ww@(fix&emit)),emit_budget=old+float(sum(un[:n])),
       emit_any=old+float(ww@(~base&emit)),full_fix=int(sum(fix)),emit_fix=int(sum(fix&emit)),
       emit_errors=int(sum(~base&emit)))
print(json.dumps(dict(source_sha=hashlib.sha256(raw).hexdigest(),R=D),indent=2))
