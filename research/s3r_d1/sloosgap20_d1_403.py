"""Audit whether two missing Fed surveys can enter the comparable C&I series."""
import argparse,json,re,subprocess
from hashlib import sha256
from pathlib import Path
from research.s3r_d1.sloosvintage_d1_386 import B,get,stamp,block
P="d7293bafbb94c1422a2d18ca272f46b9cb5fdad9"
DOC={"202001":"sloos-202001-table-1.htm","202009":"sloos-202009-table1.htm"}
def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    for k,t in DOC.items():
        for n in (f"sloos-{k}.htm",t):
            p=subprocess.run(["curl","-sSL","--max-filesize","1048576","--max-time","12",
                              "-o",str(root/n),"-w","%{http_code} %{content_type} %{url_effective}\n",B+n],
                             capture_output=True,check=True)
            (root/(n+".http")).write_bytes(p.stdout)
def run(root):
    rows={}
    for k,table in DOC.items():
        summary=f"sloos-{k}.htm"
        h,h0=get(root,summary);t,h1=get(root,table);ds=stamp(h);dt=stamp(t)
        assert f'href="/data/sloos/{table}"' in h
        r=dict(summary=B+summary,table=B+table,summary_sha256=h0,table_sha256=h1,
          summary_last_update=ds.isoformat(),table_last_update=dt.isoformat(),
          pdf_urls=["https://www.federalreserve.gov"+x for x in sorted(set(re.findall(r'href="(/data/documents/[^"]+fullreport\.pdf)"',h)))])
        a=re.findall(r'<p id="q1-1"[^>]*>(.*?)</p>',t,re.S)
        b=re.findall(r'<p id="q1-2"[^>]*>(.*?)</p>',t,re.S)
        comparable=(len(a)==len(b)==1 and "large and middle-market firms" in a[0] and "small firms" in b[0])
        r["comparable"]=comparable
        if comparable:
            r["large_middle"],r["small"]=block(t,1),block(t,2)
        else:
            assert "Main Street Lending Program" in h and "Main Street Lending Program" in t
            r["reason"]="supplementary_program_specific_survey"
        rows[k]=r
    assert rows["202001"]["comparable"] and not rows["202009"]["comparable"]
    return dict(cycle="D1-403",protocol=P,fit=False,publication_hour_verified=False,editions=rows,
      implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("daily403/private")
    if a.fetch:fetch(root)
    print(json.dumps(run(root),sort_keys=True,indent=2))
