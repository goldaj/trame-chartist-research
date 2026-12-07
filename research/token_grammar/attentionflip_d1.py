"""Small bilingual view ratio contrast, not a price model."""
import argparse,json
from hashlib import sha256
from pathlib import Path
from statistics import median,quantiles
from research.token_grammar import attentionpair_h1 as en

PROTOCOL="7b6705d48b140f2676ff10e4511d9f223f37936b"
PINS={"Bitcoin":"052bc43d2bfb8497f9c4c726cc3ab7b383658495f8c7d9ab544f8288d3995d3c",
      "Gold":"5fb330071de240f7e90fca02cd8bba525709640a54ab2c6e8ac82478be8310a2"}

def parse(body,name):
    x=json.loads(body)
    assert all(v["project"] in ("fr.wikipedia","fr.wikipedia.org") for v in x["items"])
    for row in x["items"]:row["project"]="en.wikipedia"
    return en.parse(json.dumps(x),name)

def contrast(a,b):
    assert len(a)==len(b)==14
    r=[x/y for x,y in zip(a,b)]
    q=quantiles(r,n=4,method="inclusive")
    sign=lambda x: (x>0)-(x<0)
    return dict(paired_days=len(a),ratio_quartiles=[q[0],median(r),q[2]],
                direction_disagreements=sum(sign(x-y)!=sign(z-w)
                   for x,y,z,w in zip(a[1:],a,b[1:],b)),direction_comparisons=len(a)-1)

def run(root,eng,fetch):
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
                obs=parse(b,d);vals[d]=obs;z.update(n_days=len(obs))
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
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.english,a.fetch),indent=2,sort_keys=True))
