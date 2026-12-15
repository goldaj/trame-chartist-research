from pathlib import Path
import sys,hashlib,json
p=Path(sys.argv[1]);m=(p/'manifest.json').read_bytes();pin="ed91c71f6ec5292555c92adbdf0d1f035b4b32a286a94dd2ec948030309d8b00"
assert hashlib.sha256(m).hexdigest()==pin
X={};n=0
for d,r in json.loads(m).items():
 if not d.startswith("2021-06"):continue
 b=(p/(d+'.json')).read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha']
 z=json.loads(b);n+=1
 def v(k):
    u=next(x for x in z[k] if x['name']=='VOLUME');assert u['call']+u['put']==u['total'];return int(u['total'])
 a,b,c,d=map(v,('SUM OF ALL PRODUCTS','INDEX OPTIONS','EQUITY OPTIONS','EXCHANGE TRADED PRODUCTS'))
 assert a==b+c+d
 for k,x in dict(total=a,index=b,equity_including_etp=c+d,etp_only=d).items():X[k]=X.get(k,0)+x
assert n==22
O=dict(total=866099522,index=39612077,equity_including_etp=826487445)
assert O['total']==O['index']+O['equity_including_etp']
print(json.dumps(dict(manifest_pin=pin,n=n,cboe=X,occ=O,descriptive_percent={k:100*X[k]/v for k,v in O.items()}),indent=2))
