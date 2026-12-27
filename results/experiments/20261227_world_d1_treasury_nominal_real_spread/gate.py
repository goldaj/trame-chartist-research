import sys,json,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
from datetime import date
from decimal import Decimal
def read(root,fields,partial):
    out={};hashes={};counts={};seen=set();missing=[]
    for y in range(2003,2022):
        p=Path(root)/f"{y}.xml"
        if not p.exists(): raise FileNotFoundError(f"{y}.xml")
        raw=p.read_bytes();hashes[str(y)]=hashlib.sha256(raw).hexdigest()
        entries=[e for e in ET.fromstring(raw).iter() if e.tag.endswith("}entry")];n=len(entries)
        assert (200 if partial and y==2003 else 230)<=n<=260,(y,n)
        for e in entries:
            p=next(x for x in e.iter() if x.tag.endswith("}properties"));d={x.tag.split("}")[-1]:x.text for x in p};day=date.fromisoformat(d["NEW_DATE"][:10])
            assert day.year==y and day.weekday()<5 and day not in seen
            seen.add(day)
            if any(not d.get(k) for k in fields):
                assert not partial and day==date(2010,10,11),day
                missing.append(day.isoformat());continue
            v=tuple(Decimal(d[k])*100 for k in fields);assert all(x.is_finite() and x==int(x) for x in v)
            out[day]=tuple(map(int,v))
        counts[str(y)]=n
    return out,hashes,counts,missing
if __name__=="__main__":
    n,nh,nc,nm=read(sys.argv[1],["BC_5YEAR","BC_10YEAR"],False)
    r,rh,rc,rm=read(sys.argv[2],["TC_5YEAR","TC_7YEAR","TC_10YEAR"],True)
    result={"nominal_hashes":nh,"real_hashes":rh,"nominal_counts":nc,"real_counts":rc,"nominal_sessions":len(n),"real_sessions":len(r),"matched":len(set(n)&set(r)),"unmatched_real":len(set(r)-set(n)),"nominal_excluded_markers":nm,"real_excluded_markers":rm}
    print(json.dumps(result,sort_keys=True,indent=2))
    assert set(r)==set(n),"joint grid mismatch"
