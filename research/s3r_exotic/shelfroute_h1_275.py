"""Public sample route diagnostic: query strings and redirect paths never logged."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from urllib.error import HTTPError,URLError
from urllib.request import build_opener,Request
from research.s3r_exotic.shelf_h1_274 import URL,NoRedirect

PROTOCOL="e0e537d73911c365e0a05ecf3c3febd1bd2d4e65"


def classify(location):
    if not location:
        return dict(route="missing_location")
    q=urlsplit(urljoin(URL,location))
    try:
        safe=q.scheme=="https" and q.username is None and q.password is None and q.port in (None,443)
        host=q.hostname or ""
    except ValueError:
        return dict(route="invalid_authority")
    tardis=host=="tardis.dev" or host.endswith(".tardis.dev")
    return dict(route="tardis_https" if safe and tardis else "outside_verified_authority",
                operator_host=host if safe and tardis else None,https=q.scheme=="https",
                query_present=bool(q.query),sample_path=q.path.endswith("/2019/07/01/BTCUSD.csv.gz"))


def check():
    for x in ("http://tardis.dev/a","https://tardis.dev.invalid/a",
              "https://tardis.dev:81/a","https://fake@tardis.dev/a"):
        assert classify(x)["route"]=="outside_verified_authority"
    a=classify("https://cdn.tardis.dev/a?secret=test")
    assert a["query_present"] and a["operator_host"]=="cdn.tardis.dev" and "secret" not in str(a)


def run(out):
    check()
    req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1"})
    try:
        with build_opener(NoRedirect()).open(req,timeout=12) as res:
            metrics=dict(http_status=res.status,route="direct_no_body_read")
    except HTTPError as e:
        with e:
            metrics=dict(http_status=e.code,**(classify(e.headers.get("Location")) if 300<=e.code<400 else dict(route="stopped")))
    except (TimeoutError,URLError):
        metrics=dict(route="network_error")
    metrics.update(protocol=PROTOCOL,source=URL,trained=False,bodies_read=0,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(metrics,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
