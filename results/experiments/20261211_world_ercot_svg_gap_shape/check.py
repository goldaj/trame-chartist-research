import bisect,hashlib,json,re,sys
from pathlib import Path
import xml.etree.ElementTree as ET
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=="49459aee760e02a1f87138afa7a3c74a52778828a49d5a59cb8a197481fceda3"
r=ET.fromstring(b)
ids={e.get("id"):e for e in r.iter()}
def values(s):
 it=re.findall(r"[mMhHlL]|[-+]?(?:\d*\.\d+|\d+)",s)
 x=y=0.;state="";j=0;pts=[]
 while j<len(it):
  if it[j].isalpha():state=it[j];j+=1
  if state.lower()=="h":
   a=float(it[j]);j+=1;x=x+a if state=="h" else a
  else:
   a,b=map(float,it[j:j+2]);j+=2
   x,y=(x+a,y+b) if state.islower() else (a,b)
   if state.lower()=="m":state="l" if state=="m" else "L"
  pts.append((x,y))
 assert all(p[0]<q[0] for p,q in zip(pts,pts[1:]));return pts
def yticks():
 ticks={}
 for e in r.iter():
  t="".join(e.itertext()).strip()
  if e.tag.rsplit("}",1)[-1]=="text" and t in ("10","20","30","40","50","60","70","80","-10","0"):
   ticks[int(t)]=float(e.get("transform").split(",")[-1][:-1])
 return ticks
a=values(ids["path30"].get("d"));d=values(ids["path40"].get("d"));g=values(ids["path50"].get("d"))
t=yticks();scale=(t[80]-t[0])/80
assert 1.4<scale<1.6
def at(p,x):
 xs=[v[0] for v in p]
 if x<xs[0]-0.03 or x>xs[-1]+0.03:return None
 j=bisect.bisect_left(xs,x)
 if j==0:return p[0][1]
 if j==len(xs):return p[-1][1]
 x0,y0=p[j-1];x1,y1=p[j];return y0+(y1-y0)*(x-x0)/(x1-x0)
def gap(p):
 seq=[]
 for x,y in a:
  z=at(p,x)
  if z is not None:seq.append((x,(y-z)/scale))
 m=max(seq,key=lambda z:z[1])
 return {"paired_vertices":len(seq),"gap_gw_approx":round(m[1],1),"position_across_forecast_plot":round((m[0]-a[0][0])/(a[-1][0]-a[0][0]),3)}
print(json.dumps({"scale_gw":scale,"vertices":[len(a),len(d),len(g)],"forecast_minus_demand":gap(d),"forecast_minus_generation":gap(g)},sort_keys=True))
