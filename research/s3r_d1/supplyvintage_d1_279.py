"""Public archive metadata only; no CSV or market rows downloaded."""
import argparse,json
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from research.s3r_d1 import krakenpage_d1_271 as proxy
PROTOCOL="6ac0d3d9ee4f147c597262a2195612c84f10465b"
ROOT="https://api.github.com/repos/coinmetrics/data"
END="2021-12-29T23:59:59Z"

def read(root,name,url,fetch):
    proxy.URL=url
    proxy.CAP=32*1024
    a=proxy.fetch(root/(name+".json"),fetch)
    if not isinstance(a,bytes): return False,None,a
    return True,json.loads(a),dict(bytes=len(a),sha256=sha256(a).hexdigest())

def run(out,fetch):
    root=Path("stable_supply_sources")
    ok,d,info=read(root,"coinmetrics_public_repo",ROOT,fetch)
    files={}
    if ok:
        assert d["full_name"]=="coinmetrics/data" and not d["private"]
        info.update(created_at=d["created_at"],branch=d["default_branch"],license_name=(d.get("license") or {}).get("name"))
        if info["created_at"]<=END:
            for tag in ("usdc","usdt_eth"):
                url=ROOT+"/commits?"+urlencode(dict(sha=info["branch"],path=f"csv/{tag}.csv",until=END,per_page=1))
                got,k,m=read(root,"vintage_"+tag,url,fetch)
                if got:
                    assert isinstance(k,list) and len(k)<=1
                    m["status"]="found" if k else "none_in_current_history"
                    if k:
                        v=k[0]
                        m.update(commit=v["sha"],committer_date=v["commit"]["committer"]["date"])
                        assert m["committer_date"]<=END
                files[tag]=m
                if m["status"].startswith(("http_3","http_4")): break
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           repo=info,files=files,trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
