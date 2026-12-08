"""H1-648: check the latest-available CES comparison before fitting JOLTS."""
from bisect import bisect_right
from datetime import datetime
from hashlib import sha256
import html,json,re
from pathlib import Path
from statistics import median
from research.token_grammar.jobflowfull_h1 import DATA,gate,utc,H,D
from research.s3r_exotic.workprint_source import parse,EMBARGO, DATES_PIN
P="undefined"
def releases():
    folder=Path("workprint_sources")
    index=(folder/"empsit-dates-2017-2021.json").read_bytes()
    assert sha256(index).hexdigest()==DATES_PIN
    data=[]
    for d in json.loads(index):
        if not "2018-10-01"<=d<"2022-01-01":continue
        date=datetime.fromisoformat(d)
        raw=(folder/("empsit_"+date.strftime("%m%d%Y")+".htm.prefix")).read_bytes()
        s=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a=EMBARGO.search(s)
        assert a and a[1]=="8:30" and datetime.strptime(a[3],"%B %d, %Y").date()==date.date()
        p,e=parse(raw,d)
        data.append((utc(date.strftime("%m%d%Y"),8,30),p is not None,e))
    return data
def asof(seq,o):
    return bisect_right(seq,o)-1
def audit(ces,k,n):
    ct=[gate(e[0],k) for e in ces]
    assert asof([0,2,7],1)==0 and asof([0,2,7],2)==1
    roots=[gate(utc(d,10,0),k) for d,*_ in DATA]
    ends=[a+n*k for a in roots]
    assert all(x<y for x,y in zip(ends,roots[1:]))
    masks={x:[] for x in ("calendar","latest","matched_both")}
    ages=[];different=0;changes=0;rejections={};paired=[]
    for i,((_,d,m,*_),a) in enumerate(zip(DATA,roots)):
        o=[a+j*k for j in range(1,n+1)]
        last=[asof(ct,b) for b in o];assert min(last)>=0
        mtime=gate(utc(d,8,30),k);same=ct.index(mtime)
        different+=sum(j!=same for j in last)
        changes+=len(set(last))>1
        ages.extend((b-ct[j])//k for b,j in zip(o,last))
        latest=all(ces[j][1] for j in set(last))
        both=latest and ces[same][1]
        for j in set(last):
            if not ces[j][1]:
                why=ces[j][2];rejections[why]=rejections.get(why,0)+1
        masks["calendar"].append(i!=0);masks["latest"].append(i!=0 and latest)
        masks["matched_both"].append(i!=0 and both)
        paired.append(dict(month=m,latest_dates=[ces[j][0].isoformat() for j in sorted(set(last))],eligible=latest,paired=both))
    out={}
    for arm,w in masks.items():
        stats={y:dict(included_editions=0,eligible_editions=0,origins=0) for y in (2019,2020,2021)}
        for i,a in enumerate(roots):
            if not w[i]:continue
            r=stats[a.year];r["included_editions"]+=1
            keep=0
            for j in range(1,n+1):
                t=a+j*k;cut=t.replace(day=1,hour=0,minute=0,second=0)-20*k
                ntrain=sum(v and e<cut for v,e in zip(w,ends))
                keep+=(ntrain>=15 and ntrain*n>=(720 if k==H else 90))
            r["origins"]+=keep;r["eligible_editions"]+=bool(keep)
        out[arm]=stats
    return dict(coverage=out,ces_changes_within_episode=changes,origins_with_newer_ces_than_same_month=different,
                age_min=min(ages),age_median=median(ages),age_max=max(ages),latest_rejections=rejections,editions=paired)
def main():
    ces=releases()
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1=audit(ces,H,72),d1=audit(ces,D,6),market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
