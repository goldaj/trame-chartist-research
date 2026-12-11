"""World: extend the frozen monthly M2 panel by pre-2021 first editions."""
from collections import Counter
import json,re,subprocess,sys
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from research.trame_parallel.world_tri_m2_cpi_asof_coverage import source,classify,real,key
from research.token_grammar.m2seamrepair_d1_826 import read as weekly
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
ROOT=Path("experiments-local")
PDF={"20200716":"0a3df3e0b829a9fc81716ba601d43c3fb39bc634267a1172bd3d43e8c24af00d",
     "20201015":"c696241b57cfbb27715793960d66521bf41aeaa532f0695f210f8d3431d10eac"}
REPLAYS={"m2earlyquarter828":"71e73b204be62ef41d497f80cf13531c90c04d4ba1477bbde1ccfd926886e744",
    "m2twomarkets829":"cff1ccca28b419e44a3a44f47dae9374922e4629d8a0c16c9b3d5dfecc4043b8"}
def new_books(c):
    B={};pins=dict(PDF);new={}
    for folder,pin in REPLAYS.items():
        raw=(ROOT/folder/"first.json").read_bytes()
        assert sha256(raw).hexdigest()==pin
        for month,v in json.loads(raw)["months"].items():
            if not v.get("first_verified"):continue
            k=key(datetime.fromisoformat(month+"-01"))
            assert k not in B
            B[k]=(datetime.fromisoformat(v["available_utc"]),v["first_values"]["growth_pct"])
    for day,prev,month,m0,m1,want in [("20200716","20200709",6,"May","June",(18044.4,18357.3)),("20201015","20201008",9,"Aug.","Sept.",(18411.9,18658.1))]:
        p=ROOT/"world_m2_extension_2020"/(day+".pdf")
        assert sha256(p.read_bytes()).hexdigest()==PDF[day]
        txt=subprocess.check_output(["pdftotext","-f","1","-l","1","-layout",str(p),"-"],encoding="utf-8")
        assert "4:30 p.m. Eastern Time" in " ".join(txt.split())
        def value(m,wanted):
            # One exact seasonally adjusted M2 in the monthly row, on page 1.
            rows=[r.split() for r in txt.splitlines() if re.match(r"^\s*"+re.escape(m)+r"\s+[0-9]",r)]
            vals=[float(r[2].replace(",","")) for r in rows]
            assert vals.count(wanted)==1
            return wanted
        a,b=value(m0,want[0]),value(m1,want[1])
        k=key(datetime(2020,month,1))
        old,e=weekly(ROOT/"m2gapcheck922/src",prev)
        pins[prev]=e["html_sha256"];assert k not in old and k not in B
        gate=datetime.strptime(day,"%Y%m%d").replace(hour=17,minute=30,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
        nom=100*(b/a-1);B[k]=gate,nom
        g,i=c[k];new[day]=dict(nominal_pct=nom,real_pct=real(nom,i),gate=max(g,gate).isoformat())
    assert len(B)==9
    d=key(datetime(2020,12,1))
    dec,cpi=c[d]
    later,L=weekly(ROOT/"m2seamrepair826/source","20210211")
    pins["20210211"]=L["html_sha256"]
    revtime=datetime(2021,2,11,22,30,tzinfo=timezone.utc)
    assert cpi==.4 and max(dec,B[d][0])<revtime
    rev=100*(later[d]/later[d-1]-1)
    asof=lambda t,rows:[v for a,v in sorted(rows) if a<=t][-1]
    fixture_t=max(dec,B[d][0])+timedelta(days=1)
    original=real(B[d][1],cpi)
    revised=real(rev,cpi)
    assert classify(original)==1 and classify(revised)==0
    assert asof(fixture_t,[B[d],(revtime,rev)])==B[d][1]
    return B,new,dict(early_real=original,revision_real=revised,future_does_not_change_past=True),pins
def run(path):
    m,c,pins=source(Path("."))
    B,add,fixture,pin=new_books(c)
    assert not (B.keys()&m.keys())
    g,_,_,_,_=load(Path("gold803/source"));g={t:x for t,x in g.items() if t<END}
    R=inputs(path);out={}
    for group,rows in [("m2_2021_only",m),("extend_2020",{**B,**m})]:
        n=Counter();seen=set()
        for a,b,_,_ in R:
            if not all(t in g for t in (a,b,a-3600,b-3600)):continue
            n["all_tri"]+=1;t=datetime.fromtimestamp(b,timezone.utc)
            ok=[k for k in rows.keys()&c.keys() if max(rows[k][0],c[k][0])<=t]
            if ok:
                k=max(ok);seen.add(k);n["ready"]+=1
                n["strictly_new_months_2020_windows"]+=k<2021*12
                n["age_over_35d"]+=t-max(rows[k][0],c[k][0])>timedelta(days=35)
        out[group]=dict(counts=n,unique_months=len(seen),unique_2020_months=sum(k<2021*12 for k in seen))
    return dict(result=out,archive_checks=add,fixture=fixture,pins=pin,prior_source_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
