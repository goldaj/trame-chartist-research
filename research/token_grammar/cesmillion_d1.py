"""D1-566: reconstruct four exact nonfarm changes from two official products."""
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
import html,json,re
from pathlib import Path
from research.token_grammar.jobflowfull_h1 import gate,utc,H,D
from research.s3r_exotic.workprint_source import parse,EMBARGO,ARCHIVE
P="undefined"
DATA=[
 ("06052020","05",130403,132912,2509,2509,1684),
 ("07022020","06",133002,137802,4800,4800,1705),
 ("08072020","07",137819,139582,1763,1763,1684),
 ("09042020","08",139543,140914,1371,1371,1664)]
def main():
    rows=[]
    for d,month,before,after,printed,highlights,line in DATA:
        u=utc(d,8,30);day=u.date().isoformat()
        f=Path("workprint_sources")/f"empsit_{d}.htm.prefix"
        raw=f.read_bytes();p,err=parse(raw,day)
        assert p is None and err=="unverified payroll headline"
        text=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a=EMBARGO.search(text)
        assert a and a[1]=="8:30" and datetime.strptime(a[3],"%B %d, %Y").date()==u.date()
        post=text[a.end():a.end()+2400]
        m=re.search(r"total nonfarm payroll employment rose by ([0-9.]+) million",post,re.I)
        assert m
        head=post[:m.start()]
        assert "September 23, 2020" in head and "new occupation classification system" in head
        assert "A-8" in head and "A-9" in head and "official unemployment rate" in head
        assert not re.search(r"\bB-[0-9]|total nonfarm",head,re.I)
        result=after-before;assert result==printed==highlights
        assert (Decimal(result)/1000).quantize(Decimal(".1"),rounding=ROUND_HALF_UP)==Decimal(m[1])
        rows.append(dict(month="2020-"+month,release=day,release_utc=u.isoformat(),
           gate_h1=gate(u,H).isoformat(),gate_d1=gate(u,D).isoformat(),old_reject=err,
           level_previous_sa_k=before,level_current_sa_k=after,exact_sa_k=result,
           headline_millions=m[1],noted_reissue_scope='CPS_household_tables',confirmed_in_same_day_highlights_k=highlights,
           ces=ARCHIVE+f"empsit_{d}.htm",line_b1=line,prefix_sha256=sha256(raw).hexdigest(),
           highlights=f"https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-{month}-2020.pdf#page=2"))
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,new_archival_values=4,clock_support_changed=False,may_08_still_excluded=True,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
