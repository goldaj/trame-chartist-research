"""World: audit age masks for employment, current CPI, and M2-real jointly."""
from bisect import bisect_right
from collections import Counter
import json,sys
from pathlib import Path
from datetime import datetime,timezone
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
from research.trame_parallel.world_tri_payroll_asof_coverage import read as jobs,PIN as jobs_pin
from research.trame_parallel.world_tri_cpi_asof_coverage import read as cpi,PIN as cpi_pin
from research.trame_parallel.world_tri_m2_cpi_asof_coverage import source
def run(path):
    R=inputs(path);x,pins,_,_,_=load(Path("gold803/source"))
    x={t:p for t,p in x.items() if t<END}
    jobs_t=[int(v[0].timestamp()) for v in jobs(None)]
    cpi_t=[int(v[0].timestamp()) for v in cpi(Path("printtime_sources"))]
    m,c,p=source(Path("."))
    real_t=sorted(int(max(m[i][0],c[i][0]).timestamp()) for i in m.keys()&c.keys())
    book=(jobs_t,cpi_t,real_t); masks=Counter();fresh=Counter();n=Counter(); combos=set(); last=None
    for a,b,_,_ in R:
        if not all(t in x for t in (a,b,a-3600,b-3600)):continue
        i=tuple(bisect_right(r,b)-1 for r in book);n["all"]+=1
        g=tuple(r[k] if k>=0 else None for r,k in zip(book,i,strict=True))
        mk=tuple(t is not None and b-t<=35*86400 for t in g)
        masks["".join(str(int(v)) for v in mk)]+=1
        ff=tuple(t is not None and b-86400<t<=b for t in g)
        fresh["".join(str(int(v)) for v in ff)]+=1
        n["any_fresh_24"]+=any(ff);n["two_or_more_fresh_24"]+=sum(ff)>=2
        if all(mk):combos.add(i);n["all_three_ready_age35"]+=1
        if all(t is not None for t in g):
            n["all_three_present_without_age"]+=1
            n["some_age_le35_not_all"]+=any(mk) and not all(mk)
        if last is not None:n["changed_any_edition"]+=last!=i
        last=i
    return dict(counts=n,age_masks=masks,fresh_masks=fresh,joint_distinct_all_ready=len(combos),roles=["jobs","CPI","M2_real"],fit=False,job_pin=jobs_pin,cpi_pin=cpi_pin)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
