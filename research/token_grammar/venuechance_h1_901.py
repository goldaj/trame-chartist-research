"""H1-901: retest transport of a four-class certificate against chance."""
from datetime import timedelta
from hashlib import sha256
import json,sys
from pathlib import Path
import numpy as np
from research.token_grammar.coinbaseminutepin_h1_889 import REV,at,rest,parquet,aggregate,compare
from research.token_grammar.coinbaseminutecrosscheck_h1_890 import OLD_19
from research.token_grammar.minutegapfork_h1_893 import runs
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="7620ca3533d19ceba52224ebc68eb286b9e49fb3"
WEEKS=("2019-04-08","2021-02-08")

def days(d):
    t=at(d)
    return [(t+timedelta(days=x)).date().isoformat() for x in range(7)]

def glyph(b,w,known,adverse):
    bp=wp=miss=0
    for j in range(len(b)):
        if not known[j]:miss+=1
        else:bp+=b[j];wp+=w[j]
        gap=abs(abs(bp)-abs(wp))
        if gap>len(b)-j-1+adverse*miss+1e-12:
            c=0 if abs(bp)>abs(wp) else 2
            q=bp if c==0 else wp
            return c+int(q>0),j+1
    return None

def geometry(src,grid,uncertain):
    b=[];w=[];known=[]
    for t in grid:
        x=src.get(t);known.append(x is not None)
        if x is None or x[-1]==0 or x[1]==x[2]:
            b.append(0.);w.append(0.);continue
        o,h,l,c,v=x
        b.append((c-o)/(h-l));w.append((min(o,c)-l-(h-max(o,c)))/(h-l))
    return glyph(b,w,known,uncertain)

def check():
    assert glyph([1,1,-1,0],[0,0,0,0],[True,True,True,False],True) is None
    assert glyph([1,1,-1,0],[0,0,0,0],[True,True,True,False],False)==(1,4)
    assert glyph([1,1,1,0],[0,0,0,0],[True,True,True,False],True)==(1,3)

def kstats(table):
    n=int(table.sum())
    r=table.sum(1);c=table.sum(0)
    p=float(np.trace(table)/n);e=float(r@c/n**2)
    return dict(n=n,table=table.tolist(),bitstamp=r.tolist(),coinbase=c.tolist(),
                observed=p,independent=e,kappa=(p-e)/(1-e) if e<1 else None)


def strat(rows):
    a=np.asarray(rows,dtype=int)
    k,x,z=a.T
    tab=np.zeros((4,4),int);np.add.at(tab,(x,z),1)
    groups=(k//604800,k//3600%24)
    # First group coordinate must encode the exact selected Monday, not epoch week.
    monday=(k+3*86400)//604800
    g=np.stack([monday,groups[1]],axis=1)
    control=np.zeros(len(k));ok=np.zeros(len(k),bool)
    for group in np.unique(g,axis=0):
        i=np.flatnonzero((g==group).all(1))
        if len(i)<2:continue
        eq=x[i,None]==z[None,i]
        control[i]=(eq.sum(1)-np.diag(eq))/(len(i)-1)
        ok[i]=True
    s=int(ok.sum())
    return dict(**kstats(tab),counterfactual=dict(support=s,
        singleton=int((~ok).sum()),
        aligned=float(np.mean(x[ok]==z[ok])) if s else None,
        different_date_same_hour=float(control[ok].mean()) if s else None))


def check_chance():
    assert kstats(np.array([[52,24],[23,1]]))["kappa"]<0
    assert kstats(np.array([[13,12,0,0],[0,13,12,0],[0,0,13,12],[11,0,0,14]]))["kappa"]>0
    # Two matched adjacent days share the same UTC hour, but not a third singleton.
    # Monday Jan 2, 2017 then Tuesday.
    monday=1483315200
    t=strat([(monday,0,0),(monday+86400,1,1),(monday+3600,2,2)])
    assert t["counterfactual"]==dict(support=2,singleton=1,aligned=1,different_date_same_hour=0)


def audit(root,out):
    check();check_chance();f=Path("input");r=Path(".")
    pins=tr.validate_minute_sources(f,r/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,60);ht,hx=read("H1",f,3600)
    hh={};analysis=Path("crossvenue03/analysis/metrics.json")
    old=json.loads(analysis.read_text())["weeks"]
    attempts=json.loads((root/"attempts.json").read_text())
    all_rows={"strict":[],"tolerant":[]}
    for d in WEEKS:
        lo=int(at(d).timestamp());hi=lo+7*86400
        a={};ok_days=[]
        for day in days(d):
            q=root/(day+".parquet")
            if not q.exists():continue
            u=int(at(day).timestamp());raw=q.read_bytes()
            assert sha256(raw).hexdigest()==attempts[day]["sha256"]
            b,meta,_=parquet(q,u,u+86400)
            if meta["outside"] or meta["idempotent_duplicates"]:continue
            assert not (a.keys()&b.keys())
            a.update(b);ok_days.append(day)
        p=Path("crossvenue03")/("coinbase_"+d[:7]+".json")
        pin=sha256(p.read_bytes()).hexdigest()
        assert pin==old[d[:7]]["sha256"]
        c,_=rest(p,lo,hi,3600,300)
        b0=(mt>lo)&(mt<=hi)
        bs={int(k)-60:tuple(t) for k,t in zip(mt[b0],mx[b0])}
        v=(ht>lo)&(ht<=hi)&(hx[:,4]>0)
        bs1=set(int(x)-3600 for x in ht[v])
        hourly=aggregate(a,lo,hi,3600)
        bad={k for k in hourly.keys()&c.keys() if min(compare({k:hourly[k]},{k:c[k]},1e-7,1e-9)["field_agreements"])!=1}
        base=[k for k in range(lo+3600,hi,3600) if k-3600 in c and k in c and k-3600 in bs1 and k in bs1]
        stage={"strict":[],"tolerant":[]}
        for k in base:
            if k-3600 in bad or k in bad:continue
            if (at(d)+timedelta(seconds=k-lo-60)).date().isoformat() not in ok_days:continue
            grid=list(range(k-1800,k,60))
            f1=[q in a for q in grid];f2=[q in bs and bs[q][-1]>0 for q in grid]
            eligible=lambda f:sum(f)>=24 and f[-1] and runs(f)<=3
            if not (eligible(f1) and eligible(f2) and all(q in bs for q in grid)):continue
            ch=geometry(a,grid,True);sh=geometry(bs,grid,True)
            if ch is None or sh is None:continue
            item=(k,sh[0],ch[0])
            stage["tolerant"].append(item)
            if all(f1) and all(f2):stage["strict"].append(item)
        for name,rows in stage.items():
            all_rows[name].extend(rows)
        hh[d]=dict(coinbase_hourly_sha256=pin,scope={n:strat(v) for n,v in stage.items()})
    pooled={n:strat(v) for n,v in all_rows.items()}
    for n,expected in (("tolerant",(148,279)),("strict",(131,248))):
        x=pooled[n]
        assert (int(np.trace(x["table"])),x["n"])==expected
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,bitstamp_h1_sha256=tr.SOURCE,revision=REV,weeks=hh,
      pooled=pooled,coinbase_files=attempts,trained=False)
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    audit(*map(Path,sys.argv[1:3]))
