"""Match SLOOS 2021 Q1 aggregate respondent counts across HTML and PDF."""
import json,re,subprocess
from hashlib import sha256
from pathlib import Path
P="abbbe8d7d6155cc01d64de42f25a2b100a8e5a43"
def digest(x):return sha256(x).hexdigest()
def check_tables(root,old,k,earlier,clock):
    p=root/f"sloos-{k}-fullreport.pdf"
    assert digest(p.read_bytes())==clock[k]["pdf_sha256"]
    source=subprocess.check_output(["pdftotext","-layout",p,"-"]).decode()
    labels=("Tightened considerably","Tightened somewhat","Remained basically unchanged",
            "Eased somewhat","Eased considerably","Total")
    raw=(old/"private"/f"sloos-{k}-table-1.htm").read_bytes()
    assert digest(raw)==earlier[k]["table_sha256"]
    h=raw.decode("utf-8-sig");data={}
    for i,heading in enumerate(("A. Standards for large and middle-market firms",
                                "B. Standards for small firms"),1):
        m=[x for x in source.split(heading)[1:] if "All Respondents" in x[:500]]
        assert len(m)==1
        segment=m[0].split("Total",1)
        assert len(segment)==2
        segment=segment[0]+"Total"+segment[1].splitlines()[0]
        pdf=[];web=[]
        for j,label in enumerate(labels):
            a=re.findall(r"^"+re.escape(label)+r" +([0-9]+) ",segment,re.M)
            rid=f"t1-{i}-"+(str(j+1) if j<5 else "t")
            b=re.findall(fr'<td[^>]*headers="t1-{i}-col1 t1-{i}-col1-b {rid}"[^>]*>\s*([0-9]+)\s*</td>',h)
            assert len(a)==len(b)==1
            pdf.append(int(a[0]));web.append(int(b[0]))
        assert sum(pdf[:-1])==pdf[-1] and sum(web[:-1])==web[-1]
        data[str(i)]=dict(pdf=pdf,html=web,identical=pdf==web)
    return data


def run():
    old=Path("daily387");root=Path("exotic472")
    h=(old/"metrics.json").read_bytes();p=(root/"metrics.json").read_bytes()
    earlier=json.loads(h)["editions"];clock=json.loads(p)["editions"]
    assert set(earlier)==set(clock) and len(earlier)==4
    editions={}
    for k in sorted(earlier):
        a,b=earlier[k],clock[k]
        v=check_tables(root/"private",old, k,earlier,clock)
        editions[k]=dict(tables=v,pdf=b["url"],html=a["table"],
          printed_clock=b["printed_release_utc"],summary_html_date=a["summary_last_update"],table_html_date=a["table_last_update"])
    return dict(cycle="D1-397",protocol=P,fit=False,editions=editions,
        input_sha256=dict(html_audit=digest(h),pdf_audit=digest(p)),implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
