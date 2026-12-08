"""D1-569: distinguish household reissues from the first-print CES number."""
from datetime import datetime
from hashlib import sha256
import html,json,re
from pathlib import Path
from research.token_grammar.jobflowfull_h1 import gate,utc,H,D
from research.s3r_exotic.workprint_source import parse,EMBARGO,ARCHIVE
P="665c48dcd3312a82337164f149eb740371c883c2"
DATA=[
 ("12062019","2019-11","November",151986,152252,266,1583,37,"veterans","2020-02-21"),
 ("01102020","2019-12","December",152238,152383,145,2284,40,"veterans","2020-02-21"),
 ("02072020","2020-01","January",151961,152186,225,1916,40,"occupation","2020-09-23"),
 ("03062020","2020-02","February",152271,152544,273,1545,43,"occupation","2020-09-23"),
 ("04032020","2020-03","March",152487,151786,-701,1649,43,"occupation","2020-09-23")]
def main():
    rows=[]
    for d,month,name,before,after,highlights,line,hline,scope,reissue in DATA:
        u=utc(d,8,30);day=u.date().isoformat()
        f=Path("workprint_sources")/f"empsit_{d}.htm.prefix"
        raw=f.read_bytes();p,err=parse(raw,day)
        assert p is None and err=="archive flags correction before headline"
        text=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a=EMBARGO.search(text)
        assert a and a[1]=="8:30" and datetime.strptime(a[3],"%B %d, %Y").date()==u.date()
        post=text[a.end():a.end()+2400];pos=post.index("THE EMPLOYMENT SITUATION -- "+name.upper()+" "+month[:4])
        note=post[:pos]
        if scope=="veterans":
            assert all(x in note for x in ("February 21, 2020","table A-5","veterans and nonveterans","text was unaffected"))
        else:
            assert all(x in note for x in ("September 23, 2020","occupation classification system","A-8, A-9, A-13, and A-14","official unemployment rate, were not affected"))
        assert re.search(r"\bB-\d|nonfarm payroll employment",note,re.I) is None
        m=re.search(r"total nonfarm payroll employment (rose|fell) by ([\d,]+) in "+name,post[pos:pos+420],re.I);assert m
        signed=int(m[2].replace(",",""))//1000 * (1 if m[1]=="rose" else -1)
        assert signed==after-before==highlights
        y,n=month.split("-")
        rows.append(dict(month=month,release=day,release_utc=u.isoformat(),gate_h1=gate(u,H).isoformat(),
           gate_d1=gate(u,D).isoformat(),old_reject=err,level_previous_sa_k=before,level_current_sa_k=after,
           exact_sa_k=signed,highlights_k=highlights,highlights_line=hline,noted_reissue_scope=scope,
           reissue_date=reissue,ces=ARCHIVE+f"empsit_{d}.htm",line_b1=line,prefix_sha256=sha256(raw).hexdigest(),
           highlights=f"https://www.bls.gov/ces/publications/highlights/{y}/current-employment-statistics-highlights-{n}-{y}.pdf#page=2"))
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,new_archival_values=5,submitted_to_backtest=False,may_08_still_excluded=True,
      no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
