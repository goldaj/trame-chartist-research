"""D1-565: audit rejection semantics; never promote rejected vintage values."""
from datetime import datetime
from hashlib import sha256
import html,json,re
from pathlib import Path
from collections import Counter
from research.token_grammar.jobflowsupport_h1 import releases,audit,H
from research.s3r_exotic.workprint_source import parse,EMBARGO,PAY
P="undefined"
def family(post,why):
    if why=="archive flags correction before headline":
        m=PAY.search(post);assert m
        head=post[:m.start()]
        if ("corrected change in total nonfarm employment" in head and "B-1" in head) or ("total nonfarm" in head and "37,000 lower" in head):
            return "explicit_headline_revision"
        if "table A-5" in head and "text was unaffected" in head:
            return "household_only_veterans_note"
        if "A-8, A-9, A-13, and A-14" in head and "official unemployment rate" in head:
            return "household_only_occupation_note"
    elif why=="unverified payroll headline":
        if re.search(r"payroll employment rose by [0-9.]+ million",post,re.I):
            return "million_unit"
        if re.search(r"payroll employment edged up in [A-Za-z]+ \(\+[0-9,]+\)",post,re.I):
            return "signed_value_in_parentheses"
        if re.search(r"while nonfarm payroll employment changed little \(\+[0-9,]+\)",post,re.I):
            return "unemployment_first_no_total_prefix"
    return "indeterminate"
def main():
    s=audit(releases(),H,72)
    out=[]
    for r in s["editions"]:
        if r["eligible"]:continue
        assert len(r["latest_dates"])==1
        d=datetime.fromisoformat(r["latest_dates"][0]);day=d.strftime("%Y-%m-%d")
        name=f"empsit_{d:%m%d%Y}.htm"
        raw=(Path("workprint_sources")/(name+".prefix")).read_bytes();v,why=parse(raw,day)
        assert v is None and why
        txt=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a=EMBARGO.search(txt);assert a
        post=txt[a.end():a.end()+2400]
        out.append(dict(reference_month_jolts=r["month"],ces_release=day,source="https://www.bls.gov/news.release/archives/"+name,
             sha256=sha256(raw).hexdigest(),original_gate=why,classification=family(post,why),promoted=False))
    assert len(out)==12 and len({x["ces_release"] for x in out})==12
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      classes=Counter(row["classification"] for row in out),by_release_year=Counter(row["ces_release"][:4] for row in out),
      audit=out,accepted_new=0,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
