"""Reproduce the ECB 2018 text audit from eight saved original English HTML pages."""
import argparse
from datetime import datetime, timedelta
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re

DAYS = "180125 180308 180426 180614 180726 180913 181025 181213".split()
PREFIX = "https://www.ecb.europa.eu/press/pr/date/2018/html/ecb.mp"
RATE_SENTENCE = r"deposit facility will remain unchanged at ([\d.]+)%, ([\d.]+)% and ([-−][\d.]+)%"
PACE = r"(?:new|current) monthly pace of €(\d+) billion"

def run(folder):
    rows = {}
    for key in DAYS:
        date = datetime.strptime(key, "%y%m%d").date()
        raw = (folder / f"{key}.html").read_bytes()
        page = unescape(raw.decode()).replace("\u00a0", " ")
        plain = " ".join(re.sub(r"<[^>]*>", " ", page).split())
        date_label = f"{date.day} {date:%B %Y}"
        if "Monetary policy decisions" not in plain or date_label not in plain:
            raise ValueError(f"Bad decision page {key}")
        rate = re.search(RATE_SENTENCE, plain)
        bp = [round(100*float(x.replace("−","-"))) for x in rate.groups()] if rate else None
        pace = re.search(PACE, plain)
        # Match only APP net purchases, not reinvestment wording.
        stop = ("confirmed" if "net purchases under the asset purchase programme (APP) will end in December 2018" in plain
                else "conditional" if ("net purchases will then end" in plain and "subject to incoming data confirming" in plain)
                else None)
        cut = ("confirmed" if "will reduce the monthly pace of the net asset purchases to €15 billion" in plain
               else "conditional" if ("will be reduced to €15 billion" in plain and stop == "conditional")
               else None)
        rows[date.isoformat()] = dict(sha256=sha256(raw).hexdigest(),
            source=f"{PREFIX}{key}.en.html", triplet_mro_mlf_deposit_bp=bp,
            current_pace_billion_eur_monthly=int(pace[1]) if pace else None,
            forward_15_billion=cut, forward_stop=stop,
            explicit_easing_bias="stands ready to increase the asset purchase programme" in plain,
            first_simulated_origin=(date+timedelta(days=2)).isoformat() + "T00:00Z")
    return dict(cycle="D1-338", fit=False, pages=rows, script_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    print(json.dumps(run(parser.parse_args().folder),indent=2,sort_keys=True,ensure_ascii=False))
