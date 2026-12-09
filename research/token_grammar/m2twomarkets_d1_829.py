"""Audit M2 pre-PAXG availability on two real-market supports."""
import json,re,sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from threading import Event
from urllib.error import URLError
from urllib.request import build_opener,Request
from zoneinfo import ZoneInfo
from lxml import html
import numpy as np
from research.token_grammar.m2vintagepanel_h1_908 import speed,NoRedirect,ROOT
from research.token_grammar.m2seamrepair_d1_826 import read as release
from research.token_grammar.macrosync_d1_824 import asof,time,M2_PIN
from research.token_grammar.worldcpihead_d1_822 import cpi_inputs,CPI_PIN
from research.token_grammar import goldnumeraire_803_719 as gold,triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.worldstate_h1_904 import rows
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="907fc6f64bf7d7d65f87683a3d99e7dc7acb26c7"
PAIRS=[(4,"20200507","20200514"),(5,"20200604","20200611"),(6,"20200702","20200709"),(7,"20200806","20200813"),(8,"20200903","20200910")]
CAP=512*1024


def acquire(folder):
    folder.mkdir(parents=True,exist_ok=True);halt=Event()
    def task(day):
        if halt.is_set():return day,dict(error="stopped after 429")
        u=ROOT+day+"/"
        try:
            q=Request(u,headers={"User-Agent":"TRAME H.6 historical research"})
            with build_opener(NoRedirect()).open(q,timeout=8) as r:
                rb=r.read(CAP+1)
                assert r.geturl()==u and r.status==200
                if len(rb)>CAP:return day,dict(error="cap")
            (folder/(day+".html")).write_bytes(rb)
            return day,dict(bytes=len(rb),sha256=sha256(rb).hexdigest())
        except (URLError,TimeoutError) as e:
            code=getattr(e,"code",None)
            if code==429:halt.set()
            return day,dict(error=type(e).__name__,status=code)
    with ThreadPoolExecutor(max_workers=2) as pool:
        a=dict(pool.map(task,[d for _,a,b in PAIRS for d in (a,b)]))
    (folder/"attempts.json").write_text(json.dumps(a,sort_keys=True)+"\n")


def gate(path,day):
    date=datetime.strptime(day,"%Y%m%d")
    t=html.fromstring(path.read_bytes())
    texts=[" ".join(x.split()) for x in t.xpath("//text()") if x.strip()]
    needle="Release Date: "+date.strftime("%B")+f" {date.day}, {date.year}"
    k=texts.index(needle)
    for v in texts[k+1:k+3]:
        z=re.fullmatch(r"(\d{1,2}:\d{2})\s*([ap])\.?m\.?\s+Eastern Time",v,re.I)
        if z:
            local=datetime.strptime(z[1]+" "+z[2].upper()+"M","%I:%M %p")
            local=date.replace(hour=local.hour,minute=local.minute,tzinfo=ZoneInfo("America/New_York"))
            return (local+timedelta(hours=1)).astimezone(timezone.utc),True
    return date.replace(tzinfo=timezone.utc)+timedelta(days=1),False


def run(root,out):
    attempts=json.loads((root/"attempts.json").read_text())
    known={}
    for day,m in attempts.items():
        p=root/(day+".html")
        if "sha256" not in m:continue
        assert sha256(p.read_bytes()).hexdigest()==m["sha256"]
        known[day]=release(root,day)
    observed={};fresh=[]
    for mn,early,late in PAIRS:
        j=2020*12+mn-1;k=f"2020-{mn:02d}"
        hit=[d for d in (early,late) if d in known and j in known[d][0]]
        item=dict(sample_presence={d:(j in known[d][0] if d in known else None) for d in (early,late)})
        if hit:
            d=hit[0];v=known[d][0];g,explicit=gate(root/(d+".html"),d)
            item.update(first=v and d,available_utc=g.isoformat(),explicit=explicit,first_values=speed(v,j),
                first_verified=(d==early or early in known))
            if item["first_verified"]:fresh.append((int(g.timestamp()),k))
            if len(hit)==2:
                item["next_edition"]=speed(known[late][0],j)
                item["growth_revision_pp"]=item["next_edition"]["growth_pct"]-item["first_values"]["growth_pct"]
        observed[k]=item
    backfill_raw=Path("experiments-local/m2earlyquarter828/first.json").read_bytes()
    backfill=json.loads(backfill_raw)["months"]
    for k,i in backfill.items():
        if i.get("first_verified"):
            fresh.append((time(i["available_utc"][:19]),k))
    prior=Path("experiments-local/m2vintagepanel908/first.json").read_bytes()
    assert sha256(prior).hexdigest()==M2_PIN
    rec=list(json.loads(prior)["rows"].values())
    ts=np.arange(time("2020-01-01"),time("2022-01-01"),tr.DAY);o=ts-2*tr.DAY
    ct,_=cpi_inputs(Path("printtime_sources/cpi-headline-2017-2021.json"));ci,cok=asof(o,ct)
    seq=[(time(x["threshold_gate_utc"][:19]),x["reference_month"]) for x in rec]
    seq+=[(time("2021-02-11T22:30:00"),"2021-01")]
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    eb={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    for month in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),month,False)
        assert meta["sha256"]==pins[month] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    g=o[:,None]-np.arange(6,-1,-1)*tr.DAY
    def exists(t,x,lag=0):return gold.on_grid(g-lag,t,x,0)[1].all(1)
    two=exists(ht[live],hx[live,3])&exists(*rows(eb))&exists(*rows(eb),7*tr.DAY)
    three=two&exists(*rows(gb))&exists(*rows(gb),7*tr.DAY)
    stats={}
    for name,p in (("original_2021",seq),("extend_2020",seq+fresh)):
        p=sorted(p);mt=np.array([a for a,_ in p]);mm=np.array([b for _,b in p])
        mi,mok=asof(o,mt)
        def scope(k):
            n=int(k.sum());months=len(np.unique(mm[mi[k]]));cpi=len(np.unique(ci[k]))
            return dict(n=n,m2_release_events=len(np.unique(mi[k])),m2_measured_months=months,
                        cpi_editions=cpi,couples=len(np.unique(np.c_[mi,ci][k],axis=0)),
                        audit_minimum=n>=90 and months>=6 and cpi>=6)
        stats[name]={}
        for label,valid in (("two",two),("three",three)):
            k=valid&cok&mok
            stats[name][label]={}
            for day in ("2021-04-01","2021-07-01"):
                split=time(day)
                stats[name][label][day]=dict(train=scope(k&(ts<split-20*tr.DAY)),
                                            evaluation=scope(k&(ts>=split)))
    out.write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_attempts=attempts,months=observed,support=stats,previous_audit_sha256=sha256(backfill_raw).hexdigest(),m2vintage_sha256=M2_PIN,cpi_sha256=CPI_PIN,
        ethbtc_pins=pins,paxg_pins=gpins,fit=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    root,out=map(Path,sys.argv[1:3])
    if "--acquire" in sys.argv:acquire(root)
    run(root,out)
