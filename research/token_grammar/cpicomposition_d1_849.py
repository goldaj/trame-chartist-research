"""Audit the component fingerprint of original, pinned BLS CPI-U news releases."""
import html,json,re,sys
from bisect import bisect_right
from datetime import datetime,timedelta
from decimal import Decimal
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from zoneinfo import ZoneInfo
from research.s3r_exotic.cpiletter_h1_226 import PIN

PROTOCOL="29c3f4e5939304a10cbc2d83e2312d12c51a9bde"
CATS=("Food","Energy","Commodities less food and energy commodities","Services less energy services")
UTC=ZoneInfo("UTC")

def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]*>"," ",s)).split())

def extract(text,headline):
    flags=re.S|re.I
    start=re.search(r'<table\b[^>]*\bid="cpipress1"[^>]*>',text,flags)
    if not start:raise ValueError("table absent")
    s=text[start.end():].split("</table>",1)[0]
    head=re.search(r"<thead\b[^>]*>(.*?)</thead>",s,flags)
    cap=re.search(r"<caption>(.*?)</caption>",s,flags)
    if not cap or "Table 1. Consumer Price Index for All Urban Consumers" not in clean(cap[1]):
        raise ValueError("caption")
    if not head:raise ValueError("thead")
    rows=re.findall(r'<tr\b[^>]*>(.*?)</tr>',head[1],flags)
    cells=lambda s:re.findall(r"<th\b[^>]*>(.*?)</th>",s,flags)
    if len(rows)!=2:raise ValueError("header rows")
    c0,c1=(list(map(clean,cells(x))) for x in rows)
    if len(c0)!=5 or "relative importance" not in c0[1].lower() or c0[-1].lower()!="seasonally adjusted percent change" or len(c1)!=8 or c1[-1]!=c1[-4]:
        raise ValueError("columns")
    table={}
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>",s[head.end():],flags):
        stub=cells(row)
        if len(stub)!=1:continue
        label=clean(stub[0])
        if label not in ("All items",*CATS):continue
        tds=list(map(clean,re.findall(r"<td\b[^>]*>(.*?)</td>",row,flags)))
        if len(tds)!=9 or label in table:raise ValueError("rows")
        table[label]=(Decimal(tds[0]),Decimal(tds[-1]))
    if set(table)!={"All items",*CATS}:raise ValueError("component missing")
    if table["All items"]!=(Decimal(100),headline):raise ValueError("headline mismatch")
    if abs(sum(table[k][0] for k in CATS)-100)>Decimal(".03"):raise ValueError("weights not exhaustive")
    return table

def glyph(a):
    s=[a[k][0]*a[k][1] for k in CATS]
    peak=max(map(abs,s))
    leaders=[CATS[i] for i,v in enumerate(s) if abs(v)==peak]
    gross=sum(map(abs,s))
    return dict(word="".join("+" if v>0 else "-" if v<0 else "0" for v in s),
        dominant=leaders[0] if len(leaders)==1 else None,
        concentration=float(peak/gross) if gross else None,
        compensation=float(1-abs(sum(s))/gross) if gross else None)

def status(gates,x):
    i=bisect_right(gates,x)-1
    return i if i>=0 and x-gates[i]<=timedelta(days=35) else None

def run(folder,out):
    base=(folder/"cpi-headline-2017-2021.json").read_bytes()
    assert sha256(base).hexdigest()==PIN
    data=json.loads(base);found=[];bad=[]
    for r in data["rows"]:
        assert "2017"<=r["day"]<"2022"
        p=folder/(r["source"].rsplit("/",1)[1]+".prefix")
        try:
            b=p.read_bytes();assert sha256(b).hexdigest()==r["prefix_sha256"] and len(b)==r["prefix_bytes"]
            actual=Decimal(str(r["headline_pct"]))
            v=extract(b.decode("utf-8","replace"),actual)
            utc=datetime.fromisoformat(r["day"]+"T"+r["time_et"]).replace(tzinfo=ZoneInfo("America/New_York")).astimezone(UTC)
            gate=utc+timedelta(minutes=90)
            found.append((r,actual,glyph(v),gate))
        except (OSError,ValueError,ArithmeticError,AssertionError) as e:
            bad.append(dict(day=r["day"],reason=str(e) or type(e).__name__))
    gates=[v[-1] for v in found]
    assert gates==sorted(set(gates))
    for i,gate in enumerate(gates):
        assert status(gates,gate)==i and status(gates,gate-timedelta(seconds=1))!=i
    assert status(gates,gates[-1]+timedelta(days=35,seconds=1)) is None
    comparable=[(a,b) for a,b in combinations(found,2) if a[1]==b[1] and a[2]["dominant"] and b[2]["dominant"]]
    diff=[(a,b) for a,b in comparable if a[2]["dominant"]!=b[2]["dominant"]]
    example=lambda r:dict(src=r[0]["source"],sha=r[0]["prefix_sha256"],gate=r[3].isoformat(),headline=float(r[1]),**r[2])
    cnt={k:sum(v[2]["dominant"]==k for v in found) for k in (*CATS,None)}
    cnt["tie"]=cnt.pop(None)
    q=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_manifest_sha256=PIN,source_admitted=len(data["rows"]),qualified=len(found),rejected=bad,
        by_dominant=cnt,comparison_pairs=len(comparable),pairs_switch_leader=len(diff),
        pairs_switch_word=sum(a[2]["word"]!=b[2]["word"] for a,b in comparable),
        first_collision=[example(v) for v in diff[0]] if diff else [],
        strict_offsets=sum(0 < v[2]["compensation"] for v in found if v[2]["compensation"] is not None),
        earliest=example(found[0]),latest=example(found[-1]),n_fits=0)
    out.write_text(json.dumps(q,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
