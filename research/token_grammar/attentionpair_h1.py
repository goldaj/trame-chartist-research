"""Small public aggregate page-view feasibility audit."""
import argparse,json
from hashlib import sha256
from pathlib import Path
from statistics import median,quantiles
import urllib.error,urllib.request
from research.token_grammar.gldzip_h1 import NoRedirect

PROTOCOL="e0d0d66015bcd614b390b30e85ecef9db5f769cf"
ARTICLES=("Bitcoin","Gold")
EXPECTED=[f"201802{d:02}00" for d in range(12,26)]
BASE="https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia.org/all-access/user"
CAP=32*1024

def request(name,body):
    u=f"{BASE}/{name}/daily/{EXPECTED[0]}/{EXPECTED[-1]}"
    q=urllib.request.Request(u,headers={"User-Agent":"TRAMEResearch/1.0 (small historical aggregate metrics sample)",
                                      "Accept":"application/json"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(q,timeout=12) as r:
            b=r.read(CAP+1)
            if len(b)<=CAP:body.write_bytes(b)
            return dict(status=r.status,over_cap=len(b)>CAP)
    except urllib.error.HTTPError as e:
        return dict(status=e.code)
    except (TimeoutError,urllib.error.URLError) as e:
        return dict(error_type=type(e).__name__)

def parse(text,article):
    a=json.loads(text)["items"]
    assert isinstance(a,list) and [x["timestamp"] for x in a]==EXPECTED
    ans=[]
    for x in a:
        assert x["article"]==article and x["project"] in ("en.wikipedia","en.wikipedia.org")
        assert x["agent"]=="user" and x["access"]=="all-access" and x["granularity"]=="daily"
        n=x["views"];assert type(n)==int and n>=0
        ans.append(n)
    return ans

def check():
    rows=[dict(timestamp=d,article="Bitcoin",project="en.wikipedia",agent="user",
               access="all-access",granularity="daily",views=i) for i,d in enumerate(EXPECTED)]
    f=lambda r:json.dumps({"items":r})
    assert parse(f(rows),"Bitcoin")==list(range(14))
    for bad in (rows[:-1],[dict(r,agent="spider") for r in rows]):
        try:parse(f(bad),"Bitcoin")
        except AssertionError:pass
        else:raise AssertionError("incorrect series accepted")
    return 3

def run(root,fetch):
    passed=check()
    root.mkdir(exist_ok=True,parents=True)
    rep={};vals={}
    for d in ARTICLES:
        pm=root/(d+".meta"); pb=root/(d+".body")
        if fetch and not pm.exists():pm.write_text(json.dumps(request(d,pb)))
        z=rep[d]=json.loads(pm.read_text())
        if z.get("status")==200 and pb.exists():
            b=pb.read_bytes();z.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
            try:
                obs=parse(b,d);vals[d]=obs;z.update(n_days=len(obs))
            except (ValueError,TypeError,KeyError,AssertionError) as e:
                z["qualification_error"]=type(e).__name__
    out=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=passed,articles=rep)
    if len(vals)==2:
        a,b=[vals[d] for d in ARTICLES]
        ratios=[(x+1)/(y+1) for x,y in zip(a,b)]
        q=quantiles(ratios,n=4,method="inclusive")
        out["paired_days"]=len(ratios)
        out["ratio_quartiles"]=list(map(lambda x:round(x,6),[q[0],median(ratios),q[2]]))
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.fetch),indent=2,sort_keys=True))
