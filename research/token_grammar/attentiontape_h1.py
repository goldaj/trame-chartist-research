"""Small public aggregate page-view feasibility audit."""
import argparse,json
from hashlib import sha256
from pathlib import Path
from datetime import date,timedelta
from research.token_grammar.attentionpair_h1 import parse as parse_pilot, EXPECTED as PILOT
from statistics import median,quantiles
import urllib.error,urllib.request
from research.token_grammar.gldzip_h1 import NoRedirect

PROTOCOL="ecf3007a44ead509b795517766a46f3d7cfccc11"
ARTICLES=("Bitcoin","Gold")
START=date(2016,12,1);END=date(2021,12,29)
EXPECTED=[(START+timedelta(days=k)).strftime("%Y%m%d00") for k in range((END-START).days+1)]
BASE="https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia.org/all-access/user"
CAP=512*1024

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
    assert parse(f(rows),"Bitcoin")==list(range(len(EXPECTED)))
    for bad in (rows[:-1],[dict(r,agent="spider") for r in rows]):
        try:parse(f(bad),"Bitcoin")
        except AssertionError:pass
        else:raise AssertionError("incorrect series accepted")
    return 3

def run(root,pilot,fetch):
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
                obs=parse(b,d)
                previous=(pilot/(d+".body")).read_bytes()
                pin={"Bitcoin":"052bc43d2bfb8497f9c4c726cc3ab7b383658495f8c7d9ab544f8288d3995d3c",
                     "Gold":"5fb330071de240f7e90fca02cd8bba525709640a54ab2c6e8ac82478be8310a2"}
                assert sha256(previous).hexdigest()==pin[d]
                assert parse_pilot(previous,d)==[obs[EXPECTED.index(k)] for k in PILOT]
                vals[d]=obs;z.update(n_days=len(obs),pilot_exact_overlap=len(PILOT))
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
    p.add_argument("--pilot",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.pilot,a.fetch),indent=2,sort_keys=True))
