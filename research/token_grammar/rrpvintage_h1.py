"""Fail closed when ALFRED vintage wrappers are truncated or fall back."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

DATES=("2021-04-01","2021-09-03","2021-09-10","2021-12-31")
ROUTE="https://alfred.stlouisfed.org/release?ob=pv&od=desc&rd={d}&rid=379&t=overnight"
PROTOCOL="d4462156c05d7e2b2d82788bf8c8dbda96b06700"

def analyze(path):
    out={}
    for d in DATES:
        f=path/f"{d}.html"
        body=f.read_bytes() if f.exists() else b""
        if len(body)>196608:
            raise ValueError("body exceeds protocol size")
        match=re.search(rb"<h1>.*?Release Date:\s*(\d{4}-\d{2}-\d{2})",body,re.I)
        found=match[1].decode() if match else None
        complete=b"</html>" in body.lower()
        has_series=re.search(rb"\bRRPONTSYD\b",body,re.I) is not None
        out[d]=dict(source=ROUTE.format(d=d),sha256=sha256(body).hexdigest(),
            bytes=len(body),header_date=found,requested_header_matched=found==d,
            template_at_size_cap=len(body)==196608,document_closed=complete,series_visible_in_capture=has_series,
            accepted_candidate_for_numeric_check=complete and found==d and has_series,
            numeric_comparison=None)
    return dict(cycle="H1-428",fit=False,protocol=PROTOCOL,days=out,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    print(json.dumps(analyze(p.parse_args().folder),indent=2,sort_keys=True))
