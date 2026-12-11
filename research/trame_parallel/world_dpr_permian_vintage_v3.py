"""Compare two original Permian oil production estimates for the same month."""
from pathlib import Path
from hashlib import sha256
from html import unescape
import json,re
BASE=Path("experiments-local/world_dpr_first_archive/sources")
FILES=[
 ("2016_12","December 12, 2016","December 2016","January 2017","2162689f8f3fae2cd5350d8c3f6505282ae5e20c534fe7435105b0a048229f20"),
 ("2017_01","January 17, 2017","January 2017","February 2017","6095ea5755f0160c1311b4c22b4039a034af8d4c18cf8329305950ed240e8a29")]
def clean(s):return ' '.join(unescape(re.sub(r'<[^>]+>',' ',s)).split())
def numeric(x):
    x=x.replace(",","").replace("+","").replace("−","-").strip()
    if x.startswith("(") and x.endswith(")"):
        return -int(x[1:-1])
    return int(x)
def one(key,pub,cur,nxt,pin):
    raw=(BASE/(key+".html")).read_bytes();assert sha256(raw).hexdigest()==pin
    s=raw.decode(errors="replace")
    assert re.search(r'Release Date:\s*'+re.escape(pub),clean(s),re.I)
    cand=[]
    for t in re.findall(r'<table\b[^>]*>.*?</table>',s,re.I|re.S):
        head=[clean(x) for x in re.findall(r'<th\b[^>]*>(.*?)</th>',t,re.I|re.S)]
        if not any(h.startswith("Oil production") and "thousand barrels/day" in h for h in head):continue
        dates=[d for h in head for d in (cur,nxt) if h in (d,'Region '+d)]
        assert dates==[cur,nxt,cur,nxt],head
        assert any(h.lower()=="change" for h in head)
        for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>',t,re.I|re.S):
            v=[clean(c) for c in re.findall(r'<td\b[^>]*>(.*?)</td>',row,re.I|re.S)]
            if v and v[0]=="Permian":
                a,b,d=[numeric(x) for x in v[1:4]]
                assert abs((b-a)-d)<=1
                cand.append((a,b,d))
    assert len(cand)==1
    return cand[0]
if __name__=="__main__":
    a,b=[one(*x) for x in FILES]
    assert FILES[0][3]==FILES[1][2]
    sg=lambda x:(x>0)-(x<0)
    print(json.dumps(dict(overlap=FILES[0][3],vintages=[dict(key=k,pin=p,release=r,months=[c,n],within_issue_sign=sg(z[2])) for (k,r,c,n,p),z in zip(FILES,[a,b])],
       matched_target_revision=b[0]-a[1],revision_sign=sg(b[0]-a[1]),naive_cross_issue_sign=sg(b[0]-a[0]),unit="thousand barrels/day",fit=False),indent=2,sort_keys=True))

