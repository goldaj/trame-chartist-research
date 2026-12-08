"""D1-506: crosswalk archived BLS revisions and compact official table."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
P="6ce9d91d7c28320d5f09120922c1e41a34a94d64"
BASE="bad6a20124a3d9bb5d150539a5d64c3213f8f7cf"
URL="https://www.bls.gov/web/empsit/cesnaicsrev.htm"
def shift(day,n):
    y,m=map(int,day[:7].split("-"));q=12*y+m-1+n
    return f"{q//12:04}-{q%12+1:02}"
def kind(a,b):
    return "continued" if a*b>0 else "opposed" if a*b<0 else "zero"
def run(src,out):
    assert shift("2021-01-08",-3)=="2020-10"
    assert kind(110,38)=="continued" and kind(99,-8)=="opposed"
    raw=src.read_bytes();rows=json.loads(raw);d=dict(rows)
    assert len(rows)==len(d)==57 and list(d)==[shift("2017-01",i) for i in range(57)]
    assert d["2021-07"][3:5]==[110,38]
    cats=Counter();diff=Counter();disagreement=[]
    for month,v in d.items():
        assert len(v)==12 and all(isinstance(z,int) for z in v)
        for k in (0,6):
            a,b,c,u,w,r=v[k:k+6];assert (b-a,c-b,c-a)==(u,w,r)
        label=kind(v[3],v[4]);rawlabel=kind(v[9],v[10])
        cats[label+"_"+rawlabel]+=1
        if label!=rawlabel:disagreement.append(month)
        for k in (3,4):
            sign=lambda p: (p>0)-(p<0)
            diff["step"+str(k-2)]+=int(sign(v[k])!=sign(v[k+6]))
    f=Path("daily496/a");pr=(f/"private_editions.json").read_bytes();ev=(f/"metrics.json").read_bytes()
    doc=json.loads(ev);old=json.loads(pr)
    assert doc["protocol"]==BASE and len(old)==50
    assert [a["gate"] for a in old]==[x["candidate_d1_gate"] for x in doc["audit"] if "candidate_d1_gate" in x]
    links={};c=Counter()
    for e in old:
        for i,k in enumerate((3,2)):
            day=e["day"];month=shift(day,-k);stage=k
            state="not_in_fixture"
            if month in d:
                state="equal" if d[month][stage+1]*1000==e["deltas"][i] else "unequal"
            links[f"{day}_{stage}"]=dict(reference_month=month,status=state)
            c[f"stage{stage}_{state}"]+=1
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      table_url=URL,normalized_table_sha256=sha256(raw).hexdigest(),
      archive_evidence_sha256=sha256(pr).hexdigest(),archive_audit_sha256=sha256(ev).hexdigest(),
      months=len(rows),discordant_categories=len(disagreement),category_pairs=cats,sign_differences=diff,
      discordant_months=disagreement,stage_crosswalk=c,edition_links=links,trained=False,
      nonadjusted_first_availability_proven=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(*map(Path,sys.argv[1:]))
