"""D1-568: check two nonstandard CES releases against B-1 and contemporary statements."""
from datetime import datetime
from hashlib import sha256
import html,json,re
from pathlib import Path
from research.token_grammar.jobflowfull_h1 import gate,utc,H,D
from research.s3r_exotic.workprint_source import parse,EMBARGO,ARCHIVE
P="e92144353ed110cbb17f51fdd5e57437924e7884"
DATA=[
 ("06072019","2019-05",151020,151095,75,1533,26,"MAY 2019",
  r"total nonfarm payroll employment edged up in May \(\+([0-9,]+)\)",
  {"March":[189,153],"April":[263,224]}),
 ("02052021","2021-01",142582,142631,49,1985,178,"JANUARY 2021",
  r"the unemployment rate fell .*?6\.3 percent in January, while nonfarm payroll employment changed little \(\+([0-9,]+)\)",
  {"November":[336,264],"December":[-140,-227]})]
def main():
    rows=[]
    for d,month,before,after,statement,line,jec_line,label,rx,revisions in DATA:
        u=utc(d,8,30);day=u.date().isoformat()
        f=Path("workprint_sources")/f"empsit_{d}.htm.prefix"
        raw=f.read_bytes();p,err=parse(raw,day)
        assert p is None and err=="unverified payroll headline"
        text=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a=EMBARGO.search(text)
        assert a and a[1]=="8:30" and datetime.strptime(a[3],"%B %d, %Y").date()==u.date()
        post=text[a.end():a.end()+1800]
        assert f"THE EMPLOYMENT SITUATION -- {label}" in post
        m=re.search(rx,post,re.I);assert m,post
        printed=int(m[1].replace(",",""))//1000
        assert printed==after-before==statement
        for period,(old,new) in revisions.items():
            n=re.search(r"for "+period+r" was revised down(?: by [\d,]+,)? from ([+-][\d,]+) to ([+-][\d,]+)",text)
            assert n and tuple(int(x.replace(",",""))//1000 for x in n.groups())==(old,new)
        rows.append(dict(month=month,release=day,release_utc=u.isoformat(),gate_h1=gate(u,H).isoformat(),
           gate_d1=gate(u,D).isoformat(),old_reject=err,level_previous_sa_k=before,
           level_current_sa_k=after,exact_sa_k=printed,same_day_commissioner_k=statement,
           previous_months_revisions_k=revisions,ces=ARCHIVE+f"empsit_{d}.htm",line_b1=line,
           prefix_sha256=sha256(raw).hexdigest(),
           commissioner=ARCHIVE+f"jec_{d}."+("pdf#page=1" if d=="06072019" else "htm"),
           commissioner_extraction_line=jec_line))
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,new_archival_values=2,submitted_to_backtest=False,may_08_still_excluded=True,
      no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
