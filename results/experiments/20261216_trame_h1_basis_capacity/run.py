import contextlib, io, json, runpy, sys, pathlib, hashlib, math
from fractions import Fraction
import numpy as np
src=pathlib.Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2ed63be65147a1aad76c157d0e0532ee22daabb61010a99ca978fe24248326a8'
with contextlib.redirect_stdout(io.StringIO()):
    D=runpy.run_path(str(src))
y,t,hit=D['y'],D['t'],D['base']
case={'both':D['ok'],'fresh_only':D['inputs'](0)[2]}
res={}
for tag,T in [('2020-21',D['test']),('2020',D['test']&(t<D['stamp']('2021'))),('2021',t>=D['stamp']('2021'))]:
    ns=[int((T&(y==c)).sum()) for c in (0,1)]
    W=[Fraction(1,2*k) for k in ns]
    def cnt(m):return [int((T&m&(y==c)).sum()) for c in (0,1)]
    def val(v):return sum(i*j for i,j in zip(v,W))
    base_ba=val(cnt(hit)); missing=Fraction(3,5)-base_ba
    out={'n':int(T.sum()),'class_counts':ns,'cut':float(base_ba),'supports':{}}
    for k,S in case.items():
        supp=cnt(S); fix=cnt(S&~hit); outside=cnt(~S&~hit)
        cap=base_ba+val(fix); remaining=max(0,Fraction(3,5)-cap)
        need=remaining; N=0
        for w,c in sorted(zip(W,outside),reverse=True):
            use=min(c,math.ceil(need/w));need=max(0,need-use*w);N+=use
        assert need==0
        by=[math.ceil(remaining/w) if c>=math.ceil(remaining/w) else None for w,c in zip(W,outside)]
        out['supports'][k]={'covered':supp,'inside_repairs':fix,
             'inside_error_incidence':sum(fix)/sum(supp),'ceiling':float(cap),'ceiling_fraction':str(cap),
             'minimum_extra_repairs':N,'class_extremes_if_available':by,
             'required_support_hours_at_current_intensity':math.ceil(sum(supp)*missing/val(fix))}
    res[tag]=out
print(json.dumps(res,indent=2,sort_keys=True))
