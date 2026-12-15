from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256, sha1
from pathlib import Path
import json,re,subprocess,sys,xml.etree.ElementTree as ET
def get(pair):
    key,q=pair
    assert re.fullmatch(r"https://www\.treasurydirect\.gov/xml/R_2021[0-9]{4}_[0-9]+\.xml",q["url"])
    p=Path(sys.argv[2])/(key+".xml")
    if p.exists(): data=p.read_bytes()
    else:
        z=subprocess.run(["curl","-fsSL","--max-time","8","--max-filesize","100000",q["url"]],capture_output=True,timeout=10)
        if z.returncode: return key,{"error":z.stderr.decode(errors="replace").strip()}
        data=z.stdout
    if sha256(data).hexdigest()!=q["sha256"]:return key,{"error":"sha256_mismatch"}
    p.write_bytes(data)
    a={x.tag.split("}")[-1]:(x.text or "").strip() for x in ET.fromstring(data).iter() if not len(x)}
    return key,a
def read_all():
    r=Path(sys.argv[1]).read_bytes()
    assert sha1(f"blob {len(r)}\0".encode()+r).hexdigest()=="eb271b2d98a362b2dc926fca1e9a49cea618aed3"
    q=json.loads(r)
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows=dict(ex.map(get,q.items()))
    return rows
from decimal import Decimal as Dec, ROUND_HALF_UP
def audit(rows):
    vals={}
    keys="BidToCoverRatio CompetitiveAccepted CompetitiveTendered SOMAAccepted SOMATendered TotalAccepted TotalTendered DirectBidderAccepted PrimaryDealerAccepted IndirectBidderAccepted".split()
    num=dict()
    for k,r in rows.items():
        if "error" in r or any(not r.get(v) for v in keys):
            vals[k]={"unavailable":True};continue
        d={v:Dec(r[v]) for v in keys}
        group_ok=sum(d[v] for v in keys[-3:])==d["CompetitiveAccepted"]
        assert group_ok
        a=d["TotalAccepted"]-d["SOMAAccepted"]
        t=d["TotalTendered"]-d["SOMATendered"]
        assert a>=d["CompetitiveAccepted"]>0 and t>=d["CompetitiveTendered"]>0
        ratio=[d["BidToCoverRatio"],t/a,d["CompetitiveTendered"]/d["CompetitiveAccepted"],d["TotalTendered"]/d["TotalAccepted"]]
        up=lambda x:x.quantize(Dec(".01"),rounding=ROUND_HALF_UP)
        num[k]=[up(x) for x in ratio]
        vals[k]={"clock":r["ReleaseTime"],"groups_sum_competitive":group_ok,"candidate_matches":dict(zip(("ex_soma","competitive","with_soma"),[up(x)==ratio[0] for x in ratio[1:]]))}
    names=("ex_soma","competitive","with_soma")
    pair=list(zip(sorted(rows),sorted(rows)[1:]))
    pair=[(a,b) for a,b in pair if a in num and b in num and int(b[6:8])==int(a[6:8])+1]
    result=dict(n_verified=len(num),n_pairs=len(pair),matches={m:sum(v.get("candidate_matches",{}).get(m,False) for v in vals.values()) for m in names})
    signs=lambda x:(x>0)-(x<0)
    result["different_change_sign"]={m:sum(signs(num[b][j]-num[a][j])!=signs(num[b][0]-num[a][0]) for a,b in pair) for j,m in enumerate(names,1)}
    result["opposite_change_sign"]={m:sum(signs(num[b][j]-num[a][j])*signs(num[b][0]-num[a][0])==-1 for a,b in pair) for j,m in enumerate(names,1)}
    result["max_abs_rounded_ratio_gap"]={m:str(max(abs(v[j]-v[0]) for v in num.values())) for j,m in enumerate(names,1)}
    return {"aggregate":result,"validation":vals}
if __name__=="__main__": print(json.dumps(audit(read_all()),indent=2))
