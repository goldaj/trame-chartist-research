import json
from collections import Counter,defaultdict
from datetime import date,timedelta
from research.trame_parallel.world_chain_intensity import read,word,PIN
def main():
 h,d=read("experiments-local/world_chain_intensity/coinmetrics-private.json")
 assert h==PIN
 seen=defaultdict(Counter)
 for t in sorted(d):
  s=[t-timedelta(days=k) for k in (2,3,4)]
  if not all(x in d for x in s):continue
  assert t<date(2022,1,1) and s[0]<t
  a,b=word(d[s[0]],d[s[1]]),word(d[s[1]],d[s[2]])
  for c in (seen[str(t.year)],seen["all"]):
   c["n"]+=1;c["equal"]+=a==b;c["same_density"]+=a[0]==b[0];c["same_fee"]+=a[1]==b[1]
   c["lost_nonzero"]+=a!=(0,0) and b==(0,0)
   c["added_nonzero"]+=a==(0,0) and b!=(0,0)
   c["reversal"]+=any(x*y<0 for x,y in zip(a,b))
 print(json.dumps({"sha256":h,"scenarios_only":True,"counts":seen},sort_keys=True,indent=2))
if __name__=="__main__":main()
