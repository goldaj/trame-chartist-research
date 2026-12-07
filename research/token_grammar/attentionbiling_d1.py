"""Bilingual attention on the entire pre-2022 window."""
import argparse,json
from hashlib import sha256
from pathlib import Path
from statistics import median,quantiles
from research.token_grammar import attentiontape_h1 as en
from research.token_grammar import attentionflip_d1 as pilot

PROTOCOL="092853b09ef6a05c234dd30e345c73170defe164"
PINS={"Bitcoin":"93019c79c832254feec0be194c51703a54f2acf3cbe0d413b7bd203bde731b57",
      "Gold":"e86975305dba141fe4d3fe4ef15019969c8b3b96eb50870810649958c606e03e"}

def parse(body,name):
    x=json.loads(body)
    assert all(v["project"] in ("fr.wikipedia","fr.wikipedia.org") for v in x["items"])
    for row in x["items"]:row["project"]="en.wikipedia"
    return en.parse(json.dumps(x),name)

def contrast(a,b):
    assert len(a)==len(b)
    r=[x/y for x,y in zip(a,b)]
    q=quantiles(r,n=4,method="inclusive")
    sign=lambda x: (x>0)-(x<0)
    return dict(paired_days=len(a),ratio_quartiles=[q[0],median(r),q[2]],
                direction_disagreements=sum(sign(x-y)!=sign(z-w)
                   for x,y,z,w in zip(a[1:],a,b[1:],b)),direction_comparisons=len(a)-1)

def run(root,eng,fr_pilot,fetch):
    assert en.check()==3 and contrast(list(range(1,15)),list(range(14,0,-1)))["direction_disagreements"]==13
    old=[]
    for k,i in PINS.items():
        raw=(eng/(k+".body")).read_bytes();assert sha256(raw).hexdigest()==i
        old.append(en.parse(raw,k))
    root.mkdir(exist_ok=True,parents=True)
    rep={};vals={}
    en.BASE=en.BASE.replace("en.wikipedia.org","fr.wikipedia.org")
    for d in ("Bitcoin","Or"):
        pm=root/(d+".meta"); pb=root/(d+".body")
        if fetch and not pm.exists():pm.write_text(json.dumps(en.request(d,pb)))
        z=rep[d]=json.loads(pm.read_text())
        if z.get("status")==200 and pb.exists():
            b=pb.read_bytes();z.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
            try:
                obs=parse(b,d)
                pin={"Bitcoin":"2900fe093f30cafa35d2eda54e3472929113fcdb1f64b3ea29b28f65a50df2dd",
                     "Or":"3f33aa66ade2eed02254173afd780a8d9293ae2d7b2b6a88af544e2c8ab9b421"}
                prior=(fr_pilot/(d+".body")).read_bytes()
                assert sha256(prior).hexdigest()==pin[d]
                assert pilot.parse(prior,d)==[obs[en.EXPECTED.index(key)] for key in pilot.en.EXPECTED]
                vals[d]=obs;z.update(n_days=len(obs),pilot_exact_overlap=14)
            except (ValueError,TypeError,KeyError,AssertionError) as e:
                z["qualification_error"]=type(e).__name__
    o=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=4,english_pins=PINS,french=rep)
    ratios=lambda p,q:[(a+1)/(b+1) for a,b in zip(p,q)]
    if len(vals)==2:o.update(contrast(ratios(vals["Bitcoin"],vals["Or"]),ratios(*old)))
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--english",type=Path,required=True)
    p.add_argument("--fr-pilot",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.english,a.fr_pilot,a.fetch),indent=2,sort_keys=True))
