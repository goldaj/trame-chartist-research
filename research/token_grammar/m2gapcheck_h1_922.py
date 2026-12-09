"""Audit original H.6 editions for missing monthly M2 prints, never fit."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
import json,re,subprocess,sys
from threading import Event
from urllib.request import build_opener,Request
from urllib.error import URLError
from zoneinfo import ZoneInfo
import numpy as np
from research.token_grammar.m2vintagepanel_h1_908 import ROOT,NoRedirect,MONTHS as M_NAMES,speed
from research.token_grammar.m2twomarkets_d1_829 import release,gate
from research.token_grammar.worldmacro_h1_916 import inputs,join,PINS,CPI_PIN
from research.token_grammar.worldstate_h1_904 import rows,read,tr,gold,MONTHS,load_month
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="36638e6d226c18eb35ed68cf6945e00e50166845"
DATES={6:("20200702","20200709","20200716","20200723"),9:("20201001","20201008","20201015","20201022")}

def acquire(root):
    root.mkdir(exist_ok=True,parents=True);stop=Event()
    def f(day):
        audit={}
        def one(k,url):
            if k=="html" and day in DATES[6][:2]:
                b=Path(f"experiments-local/m2twomarkets829/source/{day}.html").read_bytes()
                src=json.loads(Path("experiments-local/m2twomarkets829/first.json").read_text())
                assert sha256(b).hexdigest()==src["source_attempts"][day]["sha256"]
            else:
                if stop.is_set():
                    audit[k]=dict(url=url,error="stopped-after-429");return False
                try:
                    with build_opener(NoRedirect()).open(Request(url,headers={"User-Agent":"TRAME H.6 public vintage audit"}),timeout=7) as r:
                        assert r.status==200 and r.geturl()==url
                        b=r.read(768*1024+1)
                    if len(b)>768*1024:raise ValueError("cap")
                except (URLError,TimeoutError,ValueError) as e:
                    code=getattr(e,"code",None)
                    if code==429:stop.set()
                    audit[k]=dict(url=url,error=type(e).__name__,status=code)
                    return False
            (root/(day+"."+k)).write_bytes(b)
            audit[k]=dict(url=url,sha256=sha256(b).hexdigest(),bytes=len(b))
            return True
        one("html",ROOT+day+"/")
        if not one("pdf",ROOT+day+"/h6.pdf"):
            one("fraser",f"https://fraser.stlouisfed.org/files/docs/releases/h6/h6_{day}.pdf")
        return day,audit
    with ThreadPoolExecutor(max_workers=2) as pool:
        a=dict(pool.map(f,[d for days in DATES.values() for d in days]))
    (root/"attempts.json").write_text(json.dumps(a,sort_keys=True)+"\n")

def pdf(path,day):
    date=datetime.strptime(day,"%Y%m%d")
    assert path.read_bytes().startswith(b"%PDF")
    s=subprocess.check_output(["pdftotext","-f","1","-l","1","-layout",str(path),"-"],encoding="utf-8")
    flat=" ".join(s.split())
    d=date.strftime("%B")+f" {date.day}, {date.year}"
    assert (d in flat or d.replace(f" {date.day},",f" {date.day:02d},") in flat)
    assert "Seasonally adjusted" in flat and "M2" in flat and "Table 1" in flat
    z=re.search(r"(\d{1,2}):(\d{2})\s*([ap])\.?m\.?\s+Eastern Time",flat,re.I)
    t=date.replace(tzinfo=timezone.utc)+timedelta(days=1)
    if z:
        hr=int(z[1])%12+(12 if z[3].lower()=="p" else 0)
        t=(date.replace(hour=hr,minute=int(z[2]),tzinfo=ZoneInfo("America/New_York"))+timedelta(hours=1)).astimezone(timezone.utc)
    year=None;book={}
    for line in s.splitlines():
        # A weekly day carries a day number or an explicit footnote; require two spaces before the M1 numeric field.
        m=re.match(r"^\s*(?:(20\d\d)[-– ]+)?([A-Za-z]+)\.?\s{2,}([0-9,]+\.\d)\s+([0-9,]+\.\d)(?=\s)",line)
        if not m or m[2].lower()[:3] not in M_NAMES:continue
        if m[1]:year=int(m[1])
        if year is None:continue
        k=year*12+M_NAMES.index(m[2].lower()[:3]);a,b=[float(q.replace(",","")) for q in m.groups()[2:]]
        assert k not in book and 1000<a<=b<100000
        book[k]=b
    assert len(book)>=4
    return book,t,bool(z)

def vintage(root):
    att=json.loads((root/"attempts.json").read_text());okay={};months={};extra=[]
    for month,days in DATES.items():
        key=2020*12+month-1
        for day in days:
            checked={}
            for fmt,meta in att[day].items():
                if "sha256" not in meta:continue
                p=root/(day+"."+fmt)
                assert sha256(p.read_bytes()).hexdigest()==meta["sha256"]
                try:
                    if fmt=="html":
                        data,_=release(root,day);at,explicit=gate(p,day)
                    else:data,at,explicit=pdf(p,day)
                    checked[fmt]=(data,at,explicit)
                except (AssertionError,ValueError) as e:
                    meta["parser"]=str(e) or type(e).__name__
            if not checked:continue
            base=list(checked.values())[0][0]
            supported=[(name,b,at,x) for name,(b,at,x) in checked.items()]
            assert all((key in b)==(key in base) for _,b,_,_ in supported)
            if key in base:
                for _,b,_,_ in supported:
                    assert [b[k] for k in range(key-2,key+1)]==[base[k] for k in range(key-2,key+1)]
            confidence=max(supported,key=lambda s:s[-1])
            okay[day]=(key in base,confidence,sorted(checked))
        index=next((i for i,d in enumerate(days) if d in okay and okay[d][0]),None)
        seen={d:(okay[d][0] if d in okay else None) for d in days};item={"observed":seen}
        if index is not None:
            v=days[index];_,(fmt,b,at,explicit),checked=okay[v]
            eligible=index>0 and all(seen[d] is False for d in days[:index])
            item.update(first=v,source=fmt,format_crosscheck=checked,explicit=explicit,available_utc=at.isoformat(),
                        verified=eligible,first_values=speed(b,key))
            if eligible:extra.append((int(at.timestamp()),f"2020-{month:02d}",[item["first_values"][k] for k in ("growth_pct","accel_pp")]))
        months[f"2020-{month:02d}"]=item
    return att,months,extra

def audit(extra):
    mt,mv,months,ct,cv=inputs()
    old=list(zip(mt,months,mv.tolist()))
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    out={}
    for name,step,lag in (("H1",tr.H1,3*tr.H1),("D1",tr.DAY,2*tr.DAY)):
        t=np.arange(time("2020-01-01"),tr.END,step);o=t-lag
        grid=o[:,None]-np.arange(6,-1,-1)*step
        def k(h,z):return gold.on_grid(grid,h,z,0)[1].all(1)
        two=k(ht[live],hx[live,3])&k(*rows(eb));three=two&k(*rows(gb))
        ci,cok,*_=join(o,ct,cv)
        for label,s in (("old",old),("new",old+extra)):
            assert len({j[1] for j in s})==len(s)
            ss=sorted(s);st=np.array([v[0] for v in ss]);sm=np.array([v[1] for v in ss]);vv=np.array([v[2] for v in ss])
            mi,mok,*_=join(o,st,vv)
            for path,mask in (("two",two),("three",three)):
                for cut in ("2021-04-01","2021-07-01"):
                    k0=mask&mok&cok
                    def count(k1):
                        return dict(n=int(k1.sum()),m2=np.unique(sm[mi[k1]]).tolist(),cpi=len(np.unique(ci[k1])),
                                    pairs=len(np.unique(np.c_[mi,ci][k1],axis=0)))
                    out["/".join((name,label,path,cut))]=dict(train=count(k0&(t<time(cut)-20*step)),
                        evaluation=count(k0&(t>=time(cut))))
    return out,epins,gpins

def main(root,out):
    att,months,extra=vintage(root);counts,e,g=audit(extra)
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      attempts=att,months=months,extra=len(extra),support=counts,h1_sha256=tr.SOURCE,
      ethbtc_pins=e,paxg_pins=g,macro_pins=PINS,cpi_sha256=CPI_PIN,fit=False)
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    root,out=map(Path,sys.argv[1:3])
    if "--acquire" in sys.argv:acquire(root)
    main(root,out)
