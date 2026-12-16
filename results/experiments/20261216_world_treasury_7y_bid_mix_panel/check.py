import hashlib,json,sys,re,subprocess
from pathlib import Path
from decimal import Decimal as D
p=Path(sys.argv[1])
raw=(p/"7y2020_21.json").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="779a2653d2688ee482430176ba3001a32bf18a86c1a3a45b7029c9644f6307d9"
src=json.loads(raw)
a=sorted((x for x in src["data"] if x["reopening"]=="No" and x["security_type"]=="Note" and x["inflation_index_security"]=="No"),key=lambda x:x["auction_date"])
assert len(a)==src["meta"]["total-count"]==len(set(x["auction_date"][:7] for x in a))==24
fields=["primary_dealer_accepted","direct_bidder_accepted","indirect_bidder_accepted","comp_accepted","bid_to_cover_ratio"]
assert all(x[k] is not None for x in a for k in fields)
out={}
pdfs={"2021-01-28":"a6e171f970c80d2397cc9b67b9198ca88dae186b72d5f58aaf4f66a39e67ecc3",
      "2021-02-25":"f6971290ebe767c7402d42728ed572b4fb0e9bd80ab0820b4a936f5c3114bdff",
      "2021-03-25":"9bcf3d235737a2c05d91eba4e8fea1add413b6a2f8859715589032506e1ad4f3"}
for x in a:
 k=x["auction_date"]
 d,dr,i,n,r=map(D,(x[f] for f in fields))
 assert d+dr+i==n and n>0
 out[k]=dict(d=float(100*d/n),r=float(r))
 if k in pdfs:
  f=p/(k.replace("-","")+".pdf")
  assert hashlib.sha256(f.read_bytes()).hexdigest()==pdfs[k]
  text=subprocess.check_output(["pdftotext","-layout",str(f),"-"],text=True)
  assert x["cusip"] in text
  assert [D(re.findall(r"\$([0-9,]+)",next(l for l in text.splitlines() if name in l))[-1].replace(",","")) for name in ("Primary Dealer 6","Direct Bidder 7","Indirect Bidder 8","Total Competitive")]==[d,dr,i,n]
  assert D(re.search(r"Bid-to-Cover Ratio:[^=]+=[ ]+([0-9.]+)",text)[1])==r
sign=lambda z:(z>0)-(z<0)
keys=list(out)
pairs=[(sign(out[b]["d"]-out[a]["d"]),sign(out[b]["r"]-out[a]["r"])) for a,b in zip(keys,keys[1:])]
diffs=[(b,out[b]["d"]-out[a]["d"],out[b]["r"]-out[a]["r"]) for a,b in zip(keys,keys[1:])]
print(json.dumps(dict(n=len(a),comparisons=len(pairs),inverse=sum(x*y==-1 for x,y in pairs),same=sum(x*y==1 for x,y in pairs),neutral=sum(x*y==0 for x,y in pairs),top_moves=sorted(diffs,key=lambda z:-abs(z[1]))[:5],pdf_matches=len(pdfs)),indent=2))
