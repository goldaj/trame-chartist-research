"""Reconstruct expectations from contemporaneous Fed loan survey tables."""
from datetime import datetime
import html,json,re
from hashlib import sha256
from pathlib import Path
P="11bb4dce2b7b30d428205c1aa8c1a94f9efb4469"
B="https://www.federalreserve.gov/data/sloos/"
IDS=("202004","202007","202010")
LABELS=("Tightened considerably","Tightened somewhat","Remained basically unchanged","Eased somewhat","Eased considerably","Total")
def digest(a):return sha256(a).hexdigest()
def get(root,n):
    b=(root/n).read_bytes();s,ct,url=(root/(n+".http")).read_text().split()
    assert s=="200" and ct=="text/html" and url==B+n and 0<len(b)<=1048576
    return b.decode("utf-8-sig"),digest(b)
def stamp(text):
    m=re.findall(r'<div\b[^>]*id="lastUpdate"[^>]*>\s*Last Update:\s*([A-Za-z]+ \d{1,2}, 2020)\s*</div>',text)
    assert len(m)==1
    return datetime.strptime(m[0],"%B %d, %Y").date()
def block(table,id_):
    head=f"t1-{id_}-"
    assert re.search(fr'id="{head}col1"[^>]*>\s*All Respondents\s*</th>',table)
    out=[];pct=[]
    for i,desc in enumerate(LABELS):
        row=head+(str(i+1) if i<5 else "t")
        s=re.findall(fr'<th\b[^>]*id="{row}"[^>]*>(.*?)</th>\s*(.*?)</tr>',table,re.S)
        assert len(s)==1 and re.sub("<[^>]+>","",html.unescape(s[0][0])).strip()==desc
        for z,bag,fn in (("b",out,int),("p",pct,float)):
            v=re.findall(fr'<td\b[^>]*headers="{head}col1 {head}col1-{z} {row}"[^>]*>\s*([\d.]+)\s*</td>',s[0][1])
            assert len(v)==1
            bag.append(fn(v[0]))
    assert sum(out[:-1])==out[-1]>0 and pct[-1]==100
    mx=max(abs(100*c/out[-1]-p) for c,p in zip(out[:-1],pct[:-1]))
    assert mx<.051
    return dict(n=out[-1],net_tightening_pct=100*(sum(out[:2])-sum(out[3:5]))/out[-1],
                max_rounding_error_pp=mx)
def run(root):
    all_={}
    for k in IDS:
        summary=f"sloos-{k}.htm";table=f"sloos-{k}-table-1.htm"
        h,h0=get(root,summary);t,h1=get(root,table)
        assert f'href="/data/sloos/{table}"' in h
        d=stamp(h);assert stamp(t)==d
        assert 'id="q1-1"' in t and 'large and middle-market firms' in t and 'id="q1-2"' in t and 'small firms' in t
        a,b=block(t,1),block(t,2)
        all_[k]=dict(summary=B+summary,table=B+table,summary_sha256=h0,table_sha256=h1,
          last_update_on_both=d.isoformat(),survey_month=k[:4]+"-"+k[4:],
          days_after_survey_month_start=(d-datetime.strptime(k,"%Y%m").date()).days,
          large_middle=a,small=b,small_minus_large_middle_pp=b["net_tightening_pct"]-a["net_tightening_pct"])
    return dict(cycle="D1-386",protocol=P,fit=False,publication_hour_verified=False,editions=all_,
          implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(Path("daily386/private")),sort_keys=True,indent=2))
