"""Reconstruct the first two C&I standards tables in the 2017 Fed archive."""
import argparse,html,json,re,subprocess
from hashlib import sha256
from pathlib import Path
from datetime import datetime
from urllib.parse import urljoin
P="f4e0fa9a6b498f1d8fb6c33a624b0c8f823dc338"
FED="https://www.federalreserve.gov"
MONTH={"201702":"2017-01","201705":"2017-04","201708":"2017-07","201710":"2017-10"}
LABELS=("Tightened considerably","Tightened somewhat","Remained basically unchanged","Eased somewhat","Eased considerably","Total")
def digest(a):return sha256(a).hexdigest()
def get(root,n,url,fetch):
    path=root/(n+".htm");meta=root/(n+".htm.http")
    if fetch:
        p=subprocess.run(["curl","-sSL","--max-filesize","1048576","--max-time","12",
            "-o",str(path),"-w","%{http_code} %{content_type} %{url_effective}\n",url],capture_output=True,check=True)
        meta.write_bytes(p.stdout)
    status,kind,actual=meta.read_text().split();raw=path.read_bytes()
    assert status=="200" and kind=="text/html" and actual==url and 0<len(raw)<=1048576
    return raw.decode("utf-8-sig",errors="replace"),digest(raw)
def link(h,parent):
    a=set(re.findall(r'href="([^"]*table1\.htm)"[^>]*>\s*Table 1\s*</a>',h,re.I))
    assert len(a)==1
    return urljoin(parent,next(iter(a)))
def stamp(h):
    a=re.findall(r"Last\s+update:\s*([A-Za-z]+ \d{1,2}, 2017)",h,re.I)
    assert len(a)==1
    return datetime.strptime(a[0],"%B %d, %Y").date()
def norm(x):return " ".join(html.unescape(re.sub("<[^>]+>","",x)).split())
def block(h,j,k):
    legacy=k=="201702"
    prefix="t1"+j
    tables=re.findall(r"<table\b[^>]*>.*?</table>",h,re.I|re.S)
    chosen=[a for a in tables if
        (re.search(fr'summary="{j}\. Standards for (?:large and middle-market|small) firms',a) if legacy
         else f'id="{prefix}col1"' in a)]
    assert len(chosen)==1
    tab=chosen[0];assert "All Respondents" in tab
    a=[];b=[]
    for label in LABELS:
        cells=[]
        for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>",tab,re.I|re.S):
            v=[norm(t) for t in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>",row,re.I|re.S)]
            if len(v)==7 and v[0]==label:cells.append(v)
        assert len(cells)==1,(k,j,label,cells)
        a.append(int(cells[0][1]));b.append(float(cells[0][2]))
    assert sum(a[:-1])==a[-1]>0 and b[-1]==100
    mx=max(abs(100*c/a[-1]-p) for c,p in zip(a[:-1],b[:-1]));assert mx<.051
    return dict(n=a[-1],net_tightening_pct=100*(sum(a[:2])-sum(a[3:5]))/a[-1],max_rounding_error_pp=mx)
def run(root,fetch):
    editions={}
    for k,m in MONTH.items():
        path=f"/data/sloos/{k}/default.htm" if k!="201702" else f"/boarddocs/SnLoanSurvey/{k}/default.htm"
        u=FED+path;h,h0=get(root,"summary-"+k,u,fetch)
        v=link(h,u);t,h1=get(root,"table-"+k,v,fetch)
        d=stamp(h);td=stamp(t);a,b=(block(t,j,k) for j in "AB")
        editions[m]=dict(summary=u,table=v,summary_sha256=h0,table_sha256=h1,
          summary_last_update=d.isoformat(),table_last_update=td.isoformat(),documentary_date=max(d,td).isoformat(),
          large_middle=a,small=b,small_minus_large_middle_pp=b["net_tightening_pct"]-a["net_tightening_pct"])
    return dict(cycle="D1-392",protocol=P,fit=False,publication_hour_verified=False,editions=editions,
                implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    x=Path("daily392/private");x.mkdir(parents=True,exist_ok=True)
    print(json.dumps(run(x,a.fetch),sort_keys=True,indent=2))
