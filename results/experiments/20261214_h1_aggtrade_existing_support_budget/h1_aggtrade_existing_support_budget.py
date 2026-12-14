from pathlib import Path
from hashlib import sha256
from datetime import date
from collections import Counter
import json,re,sys
def run(source,n_min_class,reference):
    p=Path(source);groups=Counter();bad=Counter();years=Counter();good=set()
    for f in p.glob('BTCUSDT-aggTrades-*.status.json'):
        d=date.fromisoformat(re.fullmatch(r'BTCUSDT-aggTrades-(\d{4}-\d{2}-\d{2})\.status\.json',f.name)[1])
        assert d.year==2019
        r=json.loads(f.read_text());z=f.with_name(f.name.replace('.status.json','.zip'))
        if not z.is_file():
            bad[r['status']]+=1;continue
        assert r['status']=='received' and z.stat().st_size==r['zip_bytes'] and sha256(z.read_bytes()).hexdigest()==r['zip_sha256']
        groups[str(d)[:7]]+=1;years[d.year]+=1;good.add(d)
    no_receipt=sum(not z.with_name(z.name.replace(".zip",".status.json")).is_file() for z in p.glob("BTCUSDT-aggTrades-*.zip"))
    maxhours=24*len(good)
    # Balanced accuracy: each repair contributes at most 50 points / smaller class size.
    return {'verified_local_zips':len(good),'zip_without_receipt':no_receipt,'date_min':str(min(good)),'date_max':str(max(good)),'per_month':groups,'receipt_without_zip':bad,'max_origins':maxhours,
      'fraction_global_pct':100*maxhours/43800,'smaller_class_size':n_min_class,'global_reference_pct':reference,
      'optimistic_upper_pct':reference+50*maxhours/n_min_class,'upper_pct_even_unverified':reference+50*(maxhours+24*no_receipt)/n_min_class,'touches_train':any(d.year<=2016 for d in good)}
if __name__=='__main__':print(json.dumps(run(sys.argv[1],int(sys.argv[2]),float(sys.argv[3])),indent=2))
