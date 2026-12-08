"""D1-497: independent cross-edition arithmetic of the BLS archive."""
from calendar import month_name
from datetime import date
from hashlib import sha256
import html,json,re
from pathlib import Path
from research.token_grammar.payrollfootnote_d1 import REL,START,extract,number
from research.s3r_exotic.workprint_source import parse
P="0e13f3a69b937ddc1b5c1fc38b0a7d97f7c8dcc7"
BASE="bad6a20124a3d9bb5d150539a5d64c3213f8f7cf"
def compare(p,n):
    if p["id"]+1!=n["id"]:return None,None
    return n["newer"][0]==p["headline"] if p["headline"] is not None else None,n["older"][0]==p["newer"][1]
def check():
    p=dict(id=1,headline=25,newer=(3,17))
    assert compare(p,dict(id=2,newer=(25,29),older=(17,21)))==(True,True)
    assert compare(p,dict(id=2,newer=(21,29),older=(17,21)))==(False,True)
    assert compare(p,dict(id=3,newer=(25,29),older=(17,21)))==(None,None)
def run(cache,audit,out):
    check();b=audit.read_bytes();doc=json.loads(b);assert doc["protocol"]==BASE and not doc["trained"]
    rows=[];missing=[]
    for e in doc["audit"]:
        d=date.fromisoformat(e["edition"]);m=12*d.year+d.month
        name="empsit_"+d.strftime("%m%d%Y")+".htm.prefix"
        raw=(cache/name).read_bytes()
        assert sha256(raw).hexdigest()==e["sha256"]
        if e.get("unmatched"):
            missing.append(e["edition"])
            continue
        s=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a,reason=extract(s,d);assert a is not None
        z=s[START.search(s).start():][:650].split(".")[0]
        v={list(month_name).index(k.capitalize()):(number(i),number(j)) for k,_,_,i,j in REL.findall(z)}
        older,newer=(v[(d.month-1-k)%12+1] for k in (3,2))
        assert a==[older[1]-older[0],newer[1]-newer[0]]
        h,_=parse(raw,e["edition"])
        rows.append(dict(id=m,day=e["edition"],headline=h["payroll"] if h else None,older=older,newer=newer))
    assert len({x["id"] for x in rows})==len(rows)
    q={x["id"]:x for x in rows}
    pairs=[]
    for m in sorted(q):
        if m-1 not in q:continue
        p,n=q[m-1],q[m]
        a,bv=compare(p,n)
        it=dict(prior=p["day"],current=n["day"],headline_chain=a,revision_chain=bv)
        if a is False:it["headline_gap"]=n["newer"][0]-p["headline"]
        if bv is False:it["revision_gap"]=n["older"][0]-p["newer"][1]
        pairs.append(it)
    counts={k:{str(v):sum(r[k] is v for r in pairs) for v in (True,False,None)} for k in ("headline_chain","revision_chain")}
    output=dict(protocol=P,prior_audit_sha256=sha256(audit.read_bytes()).hexdigest(),
      implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),pairs=pairs,counts=counts,
      excluded_editions=missing,trained=False,publication_proven=False)
    out.write_text(json.dumps(output,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    import sys
    run(*map(Path,sys.argv[1:]))
