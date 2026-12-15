import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes();s=raw.decode();gate_source_sha=hashlib.sha256(raw).hexdigest()
exec(compile(s[:s.index('R={}')],str(src),'exec'))
D={}
for year in (2020,2021):
    m=yr==year
    Y=y[m];B=base[m];Q=pref[m];p0=pr[m]; ref=(B>p0)==Y;h=(Q>p0)==Y
    ww=np.where(Y,.5/Y.sum(),.5/(~Y).sum());old=float(ww@ref);fix=h&~ref
    r={}
    for k,g in [('latest',v[m][:,-1]),('two',v[m].sum(1)>=2)]:
        n=int(sum(g&(ref!=h)));un=np.sort(ww[fix&g])[::-1]
        r[k]=dict(emit=int(sum(g)),budget=n,emit_menu=old+float(ww@(fix&g)),emit_budget=old+float(sum(un[:n])),
              emit_any=old+float(ww@(~ref&g)),emit_fix=int(sum(fix&g)),emit_errors=int(sum(~ref&g)))
    D[year]=dict(n=len(Y),baseline=old,menu=old+float(ww@fix),full_fix=int(sum(fix)),gates=r)
print(json.dumps(dict(gate_source_sha=gate_source_sha,overlay_source_sha=hashlib.sha256(raw).hexdigest(),results=D),indent=2))
