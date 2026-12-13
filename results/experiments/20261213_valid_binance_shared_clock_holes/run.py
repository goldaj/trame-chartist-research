from datetime import datetime,timezone
from collections import Counter
import csv,io,zipfile,hashlib,sys,json
from pathlib import Path
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def sha(b):return hashlib.sha256(b).hexdigest()
META=[('ETHBTC','bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f',24,36),
      ('PAXGUSDT','8463f2d9a4968393181722b8efce1f70f4c00d9b100a46f9b9113e6c43255dbb',16,48)]
def read(root,p):
    sym,digest,n,span=p;root=Path(root)
    files=sorted(root.glob(f'{sym}-1h-202[01]-*.zip.CHECKSUM'))
    assert len(files)==n and sha(b''.join(x.read_bytes() for x in files))==digest
    live=set();bad={};allset=set()
    for f in files:
        p=root/f.stem;assert sha(p.read_bytes())==f.read_text().split()[0]
        with zipfile.ZipFile(p) as z,z.open(z.namelist()[0]) as b:
            for r in csv.reader(io.TextIOWrapper(b)):
                ms,end=int(r[0]),int(r[6]);assert y0(2020)*1000<=ms<y0(2022)*1000
                t=ms//1000+H;assert t not in allset;allset.add(t)
                V,B=float(r[5]),float(r[9]);q=[]
                if ms%(H*1000)!=0 or end-ms!=H*1000-1:q.append('clock')
                if not V>0:q.append('empty_volume')
                if not 0<=B<=V:q.append('taker_outside')
                if q:bad[t]='+'.join(q)
                else:live.add(t)
    return live,bad,allset,span
def comp(a,b):
    return dict(a=len(a),b=len(b),both=len(a&b),only_a=len(a-b),only_b=len(b-a),jaccard=len(a&b)/len(a|b) if a|b else None)
def clusters(a):
    s=sorted(a);return sorted(Counter(v-i*H for i,v in enumerate(s)).values(),reverse=True)
def main(e,p):
    rails=[read(path,m) for path,m in zip((e,p),META)]
    cohort=set(range(y0(2021),y0(2022),H));missing=[];h1=[];j1=[];bad2021=[]
    for live,bad,allset,span in rails:
        missing.append(cohort-live)
        h1.append({t for t in cohort if all(o in live for o in range(t-7*H,t-H,H))})
        j1.append({t for t in cohort if t%(24*H)==0 and all(o in live for o in range(t-(24+span)*H,t-24*H,H))})
        d={t:q for t,q in bad.items() if t in cohort}
        bad2021.append(dict(reasons=Counter(d.values()),absent_rows=len(cohort-allset),any_invalid=len(d)))
    print(json.dumps(dict(H1=comp(*h1),J1=comp(*j1),raw_holes=comp(*missing),
       shared_run_lengths=clusters(missing[0]&missing[1]),archive_reasons_2021=bad2021),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
