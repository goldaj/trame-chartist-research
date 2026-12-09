"""Edition-weighted slow SPF state, no intraday announcement claim."""
import json,re,sys,subprocess
from hashlib import sha256
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.recessshape_h1_839 import BASE,iso
PROTOCOL="3eea58aec428b088f019efe753b290fef40aa7f8"
WINDOW=tuple(range(2013,2022))
DAY=86400

def releases(root):
    cal=(root/"dates.txt").read_text()
    result=[]
    for yr in WINDOW:
        i=cal.split(f"{yr} Q1",1)[1]
        dates=re.findall(r"(\d{1,2}/\d{1,2}/\d{2})\s+(\d{1,2}/\d{1,2}/\d{2})",i)[:4]
        assert len(dates)==4
        for q,(deadline,d) in enumerate(dates,1):
            announced=iso(d,"%m/%d/%y")
            a=dict(year=yr,quarter=q,release=announced.isoformat(),deadline=iso(deadline,"%m/%d/%y").isoformat(),
                   url=f"{BASE}/{yr}/spfq{q}{str(yr)[-2:]}.pdf?la=en")
            try:
                doc=root/f"{yr}_{q}.pdf"
                s=subprocess.check_output(["pdftotext","-layout",str(doc),"-"],text=True,stderr=subprocess.DEVNULL)
                assert announced==iso(re.search(r"Release Date:\s*([A-Za-z]+ \d{1,2}, \d{4})",s)[1],"%B %d, %Y")
                sec=s.split("Risk of a Negative Quarter (%)",1)[1][:1150]
                lst=re.findall(r"(\d{4}):\s*Q([1-4])\s+(N\.A\.|\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)",sec)[:5]
                assert len(lst)==5 and (int(lst[0][0]),int(lst[0][1]))==(yr,q)
                rev=[round(float(v)-float(u),1) for _,_,u,v in lst if u!="N.A."]
                assert len(rev)==4
                a.update(level=float(lst[1][3]),revision=rev,sha256=sha256(doc.read_bytes()).hexdigest())
            except (subprocess.CalledProcessError,AssertionError,IndexError,ValueError,TypeError):
                a["error"]="original PDF or required field not validated"
            result.append(a)
    return result

def clock(a,days):
    ny=ZoneInfo("America/New_York")
    d=iso(a["release"],"%Y-%m-%d")
    return int(datetime.combine(d+timedelta(days=days),time(),ny).timestamp())

def episode_summary(t,y,p,pp,group):
    ids=np.unique(group); n=len(ids)
    draws=np.random.default_rng(20261209).integers(n,size=(2000,n))
    result={}; vals={}
    for k,v in pp.items():
        tab=tr.confusion(y,v,p);blocks=np.stack([tab[group==j].sum(0) for j in ids])
        vals[k]=tr.ba(blocks[draws].sum(1))
        result[k]=dict(ba=float(tr.ba(tab.sum(0))),brier=float(np.mean((v-y)**2)),
                       changes=int(np.count_nonzero((v>p)!=(pp["base"]>p))))
    dif={}
    for k,v in vals.items():
        if k=="cross":continue
        d=vals["cross"]-v
        dif[k]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),lower_corrected=float(np.quantile(d,.05/(len(vals)-1))))
    return dict(n=len(t),episodes=n,scores=result,paired=dif)

def run(source,out):
    ed=releases(source)
    usable=np.array(["error" not in a for a in ed]);years=np.array([a["year"] for a in ed])
    counts=dict(train=int((usable&(years<2017)).sum()),monitor=int((usable&(years>=2017)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      calendar_sha256=sha256((source/"dates.txt").read_bytes()).hexdigest(),editions=ed,qualified=counts)
    out.mkdir(parents=True,exist_ok=True)
    if counts["train"]>=12 and counts["monitor"]==20:
        dt,base=tr.daily_record(Path("."),38)
        t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
        assert len(t)==1826 and t.max()<tr.END
        hs=Path("input");assert sha256(tr.files(hs,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
        ht,hx=read("H1",hs,tr.H1)
        ts=ht[(ht>=int(np.datetime64("2013-01-01","s").astype(int)))&(ht%DAY==0)]
        h,complete=gather(ht,np.log(hx[:,3]),ts,DAY,1);yy=h[:,-1]>h[:,0]
        ii=np.searchsorted(ts,t)
        np.testing.assert_array_equal(ts[ii],t);np.testing.assert_equal(yy[ii],y)
        o=ts-DAY
        design={}
        for lag in (1,2):
            dates=np.array([clock(d,lag) for d in ed]);j=np.searchsorted(dates,o,side="right")-1
            j0=j.clip(0)
            age=(o-dates[j0])/DAY
            ok=complete&(j>=0)&usable[j0]&(age>=0)&(age<=100)
            quarter=np.array([a["quarter"] for a in ed])[j0]
            c=np.c_[age/100,np.cos(quarter*np.pi/2),np.sin(quarter*np.pi/2)]
            lev=np.array([a.get("level",0)/100 for a in ed])[j0]
            revisions=np.array([a.get("revision",[0]*4) for a in ed])[j0]/100
            design[lag]=(j0,ok,c,np.c_[c,lev],np.c_[c,lev,revisions])
        j1,k1,c,l,x=design[1];j2,k2,_,_,x2=design[2]
        guard=k1&k2
        trn=guard&(years[j1]<2017)&(years[j2]<2017)&(ts<int(np.datetime64("2017-01-01","s").astype(int))-20*DAY)
        mon=guard[ii]&(years[j1[ii]]>=2017)&(years[j2[ii]]>=2017)
        pred={"base":q.copy()}; train_counts={}
        for k,j,m in (("cross",j1,x),("calendar",j1,c),("level",j1,l),("lag",j2,x2)):
            g=np.unique(j[trn]);train_counts[k]=len(g)
            assert len(g)>=12
            M=np.vstack([m[trn&(j==z)].mean(0) for z in g]);Y=np.array([yy[trn&(j==z)].mean() for z in g])
            X=np.vstack([M,m[ii[mon]]]);train=np.r_[np.ones(len(g),bool),np.zeros(mon.sum(),bool)]
            v=q.copy();v[mon]=np.clip(q[mon]+.5*fit(X,np.r_[Y,np.zeros(mon.sum())],train,np.arange(len(g),len(X))),0,1)
            pred[k]=v
        result.update(reference_sha256=base,train_editions=train_counts,train_days=int(trn.sum()),monitor_days=int(mon.sum()),
          matched=episode_summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pred.items()},j1[ii[mon]]),
          pooled={k:dict(ba=float(tr.ba(tr.confusion(y,v,p).sum(0))),brier=float(np.mean((v-y)**2))) for k,v in pred.items()})
        np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=mon,**pred)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
