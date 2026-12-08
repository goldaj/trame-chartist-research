"""H1-622: first half of 2019 PPI, before pandemic-era releases."""
from hashlib import sha256
from pathlib import Path
import json
from industrynormal_d1 import DATA as G17
import claimindustrygap_h1 as clocks
from ppicrisislate_d1 import collect,aggregate
PROTOCOL="0014fb93e7fbd54615445b8be0681ce5a82972b4"
PPI=[
 ("01152019","EST","2018-12",[-.2,-.4,-.1,0]),
 ("02142019","EST","2019-01",[-.1,-.8,.3,.2]),
 ("03132019","EDT","2019-02",[.1,.4,0,.1]),
 ("04112019","EDT","2019-03",[.6,1.,.3,0]),
 ("05092019","EDT","2019-04",[.2,.3,.1,.4]),
 ("06112019","EDT","2019-05",[.1,-.2,.3,.4])]
def main():
    rows=collect(PPI,G17[:6])
    matches=[]
    for sd,*_ in clocks.CLAIMS:
        u=clocks.utc(clocks.date(sd),8,30).isoformat()
        matches.extend(z["ppi_utc"] for z in rows if z["ppi_utc"]==u)
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,summary=aggregate(rows),same_embargo_as_already_verified_claims=matches,
      separate_revision=dict(month="2018-12",initial=-.2,later=-.1,first=L(PPI[0][0]),subsequent=L(PPI[1][0])),
      no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
def L(s):return f"https://www.bls.gov/news.release/archives/ppi_{s}.htm"
if __name__=="__main__":main()
