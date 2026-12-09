"""Reconcile weekly-format first observations and their monthly-format revision."""
import json,re,subprocess,sys
from datetime import datetime,timezone,timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
from lxml import html
import numpy as np
from research.token_grammar.m2vintagepanel_h1_908 import speed,MONTHS
from research.token_grammar.macrosync_d1_824 import time,asof,M2_PIN
from research.token_grammar.worldcpihead_d1_822 import cpi_inputs,CPI_PIN
from research.token_grammar import triscope as tr
PROTOCOL="e4bebf4dba159f51584aee626800bf61b4393923"
ROOT="https://www.federalreserve.gov/releases/h6/"
DATES="20161201 20161208 20161215 20161222 20210204 20210211 20210223".split()


def read(src,day):
    date=datetime.strptime(day,"%Y%m%d")
    p=src/(day+".html");raw=p.read_bytes()
    assert 0<len(raw)<512*1024
    doc=html.fromstring(raw)
    texts=[" ".join(x.split()) for x in doc.xpath("//text()") if x.strip()]
    needle="Release Date: "+date.strftime("%B")+f" {date.day}, {date.year}"
    k=texts.index(needle)
    tab=doc.xpath("//table[@id='t1tg1']")
    assert len(tab)==1
    s=" ".join(tab[0].text_content().split())
    assert "Seasonally adjusted" in s and "M2" in s
    book={}
    for row in tab[0].xpath(".//tr"):
        r=[" ".join(w.text_content().split()) for w in row.xpath("./th|./td")]
        z=re.fullmatch(r"([A-Za-z]+)\.?\s+(20\d\d)",r[0]) if r else None
        if z:
            key=int(z[2])*12+MONTHS.index(z[1].lower()[:3])
            a,b=[float(x.replace(",","")) for x in r[1:3]]
            assert key not in book and 1000<a<=b<100000
            book[key]=b
    latest=max(book)
    evidence=dict(html_sha256=sha256(raw).hexdigest(),source=ROOT+day+"/")
    if day in ("20210211","20161215"):
        path=src/(day+".pdf");pdf=path.read_bytes()
        assert 0<len(pdf)<512*1024 and pdf.startswith(b"%PDF")
        txt=subprocess.check_output(["pdftotext","-layout",str(path),"-"],encoding="utf-8")
        assert "4:30 p.m. Eastern Time" in " ".join(txt.split())
        local=date.replace(hour=16,minute=30,tzinfo=ZoneInfo("America/New_York"))
        evidence.update(pdf_sha256=sha256(pdf).hexdigest(),pdf_source=ROOT+day+("/h6.pdf" if day=="20210211" else "/H6.pdf"))
    elif day=="20210223":
        assert "1:00 p.m. Eastern Time" in texts[k+1:k+3]
        local=date.replace(hour=13,tzinfo=ZoneInfo("America/New_York"))
    else:
        local=None
    evidence["latest_month"]=f"{latest//12:04d}-{latest%12+1:02d}"
    evidence.update(speed(book,latest))
    if local is not None:evidence["printed_utc"]=local.astimezone(timezone.utc).isoformat()
    return book,evidence


def run(root,out):
    d={k:read(root,k) for k in DATES}
    a=2021*12;b=2016*12+10
    for target,before,after in [(a,"20210204","20210211"),(b,"20161208","20161215")]:
        assert target not in d[before][0] and target in d[after][0]
    assert b not in d["20161201"][0]
    for k,j in [("20210223",a),("20161222",b)]:
        assert j in d[k][0]
    old=Path("experiments-local/m2vintagepanel908/first.json").read_bytes()
    assert sha256(old).hexdigest()==M2_PIN
    audit_old=json.loads(Path("experiments-local/macrosync824/first.json").read_text())
    assert audit_old["market_days"]==audit_old["n_calendar"]==365
    monthly=list(json.loads(old)["rows"].values())
    t=np.array([time(v["threshold_gate_utc"][:19]) for v in monthly])
    w=time(d["20210211"][1]["printed_utc"][:19])+tr.H1
    assert w<t[0] and 11*tr.DAY<t[0]-w<12*tr.DAY
    ts=np.arange(time("2021-01-01"),time("2022-01-01"),tr.DAY);o=ts-2*tr.DAY
    ct,_=cpi_inputs(Path("printtime_sources/cpi-headline-2017-2021.json"));ci,cok=asof(o,ct)
    fitdate=ts<time("2021-04-01")-20*tr.DAY
    def support(x,month):
        j,ok=asof(o,x)
        common=cok&ok
        def scope(z):
            return dict(dates=int(z.sum()),m2_editions=int(len(np.unique(j[z]))),cpi_editions=int(len(np.unique(ci[z]))),
                m2_reference_months=len(np.unique(month[j[z]])),couples=len(np.unique(np.c_[j,ci][z],axis=0)))
        return dict(total=scope(common),training=scope(common&fitdate),monthly_m2_available=int(ok.sum()))
    raw_month=np.array([v["reference_month"] for v in monthly])
    policies=dict(monthly_only=support(t,raw_month),first_measure_only=support(np.r_[w,t[1:]],raw_month),
                  first_measure_and_revision=support(np.r_[w,t],np.concatenate((raw_month[:1],raw_month))))
    assert policies["monthly_only"]["total"]["dates"]==audit_old["joined_market"]["n"]
    obs=d["20161215"][1]["growth_pct"];cpi=.2
    checks=dict(actual_day="2016-12-15",cpi_utc="13:30",regular_equity_close_utc="21:00",m2_utc="21:30",
                cpi_source="https://www.bls.gov/news.release/archives/cpi_12152016.htm",real_m2_proxy_pct=100*((1+obs/100)/(1+cpi/100)-1))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence={k:v for k,(_,v) in d.items()},earlier_jan_availability_hours=(t[0]-w)/3600,
      monthly_vintage_sha256=M2_PIN,cpi_sha256=CPI_PIN,case_2016=checks,policies=policies,fit=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(*map(Path,sys.argv[1:3]))
