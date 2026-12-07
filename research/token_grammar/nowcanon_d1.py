"""One bounded canonical Atlanta Fed metadata probe."""
import argparse,json
from pathlib import Path
from research.token_grammar import nowbook_d1 as base

PROTOCOL="3ef9d7f7445d401845d126213c2fa6b4a3418bc4"
URL=("https://www.atlantafed.org/-/media/Documents/cqer/researchcq/gdpnow/"
     "GDPTrackingModelDataAndForecasts.xlsx?hash=747962CAAD5279CA91D71980DC92F5BC&la=en")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    passed=base.check()
    base.URL=URL
    if a.fetch and not a.cache.exists():a.cache.write_text(json.dumps(base.run()))
    print(json.dumps(dict(json.loads(a.cache.read_text()),fixture_assertions=passed,
                          protocol=PROTOCOL,btc_fit=False),sort_keys=True,indent=2))
