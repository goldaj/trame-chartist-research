"""H1-623: close the 2019 ordinary PPI–G.17 calendar."""
from hashlib import sha256
from pathlib import Path
import json
from industrynormal_d1 import DATA as G17
import claimindustrygap_h1 as clocks
from claimindustrysame_d1 import DATA as late_claims
from ppicrisislate_d1 import collect,aggregate
from ppiprecrisis_h1 import PPI as EARLY
PROTOCOL="0111e2f681064e3f7e488175e3c7060a78c4fb7f"
LATE=[
 ("07122019","EDT","2019-06",[.1,-.4,.4,0]),
 ("08092019","EDT","2019-07",[.2,.4,-.1,-.1]),
 ("09112019","EDT","2019-08",[.1,-.5,.3,.4]),
 ("10082019","EDT","2019-09",[-.3,-.4,-.2,0]),
 ("11142019","EST","2019-10",[.4,.7,.3,.1]),
 ("12122019","EST","2019-11",[0,.3,-.3,0])]
def main():
    first=collect(EARLY,G17[:6]);last=collect(LATE,G17[6:]);rows=first+last
    known=[(a,None) for a,*_ in clocks.CLAIMS]+[(a,opa) for a,opa,*_ in late_claims]
    matches=[]
    for sd,opa in known:
        u=clocks.utc(clocks.date(sd),8,30).isoformat()
        f=(f"https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/{opa}.pdf" if opa else
            f"https://oui.doleta.gov/press/2019/{sd[4:]+sd[2:4]}.pdf")
        matches.extend(dict(when=u,claims_pdf=f+"#page=1",ppi=x["ppi_url"]) for x in rows if x["ppi_utc"]==u)
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_sha256=sha256(Path(__file__).with_name("ppiprecrisis_h1.py").read_bytes()).hexdigest(),
      new_rows=last,new_aggregate=aggregate(last),full_2019=aggregate(rows),
      same_embargo_on_fixed_12_claims=matches,reserve_opened=False,no_fit=True),indent=2,sort_keys=True))
if __name__=="__main__":main()
