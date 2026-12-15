from pathlib import Path
from hashlib import sha1
import numpy as np
import sys,json
def raw(p,pin):
 r=Path(p).read_bytes()
 assert sha1(f"blob {len(r)}\0".encode()+r).hexdigest()==pin
 return r.decode('utf-8')
def cert(u,v,month):
 eq=u!=v
 mo=[float(eq[month==m].mean()) for m in np.unique(month)]
 return dict(n=len(eq),disagrees=int(eq.sum()),monthly_95=sum(x>=.95 for x in mo),monthly_99=sum(x>=.99 for x in mo),monthly_exact=sum(x==1. for x in mo),annual_exact=bool(eq.all()),min=float(min(mo)),max=float(max(mo)))
def inspect(t,y,c,Q,ep):
 out={}
 nat="twin" if "twin" in Q else "cut"
 for year in (2020,2021):
  sel=(t>=ep(year))&(t<ep(year+1));month=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  decisions={k:v[sel]>c[sel] for k,v in Q.items()}
  no=decisions["receipt_context"]; origin=decisions[nat]
  certs={k:cert(no,decisions[k],month) for k in (nat,"sealed_online")}
  yy=y[sel];w=np.where(yy,50./yy.sum(),50./(~yy).sum())
  ok=np.any([v0==yy for k,v0 in decisions.items() if k!="receipt_context"],axis=0)
  extra=(~ok)&(no==yy)
  if certs[nat]["annual_exact"]: assert (ok|extra).all()
  out[year]=dict(n=len(yy),certificate_label_free=certs,legitimate_ceiling_pct=float(w[ok].sum()),degenerate_capped_ceiling_pct=float(w[ok|extra].sum()),extra_correct_if_misclassified=int(extra.sum()),native=float(w[origin==yy].sum()))
 return out
def main():
 h1=raw(sys.argv[1],"b131861e2fe1e6255218dd94e78236c84ab96203")
 d1=raw(sys.argv[2],"66f28484a09743ae4bdee6dd824c9dbe6a6953e9")
 assert 'H=86400;D=H' in d1 and 'np.all(t%H==0)' in d1
 for horizon in ('H1','D1'):
  c=h1
  if horizon=="D1":
   for a,b in (
    ("H=3600;D=24*H","H=86400;D=H"),
    ("ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"),
    ("exotic54/private_predictions.npz","daily39/private_predictions.npz"),
    ('"t","y","cut","prior"','"t","y","additive","prior"'),
    ("assert np.all(np.diff(t)>0)","assert np.all(np.diff(t)==H) and np.all(t%H==0)"),
    ("valid,t,label,96","valid,t,label,4"),
    (",a,96",",a,4"),
    ('"cut"','"twin"')
   ):
    assert c.count(a)>0
    c=c.replace(a,b)
  assert c.count(" re={}")==1
  c=c.replace(" re={}"," return inspect(t[e],y[e],c[e],Q,ep)\n re={}")
  o={"__name__":"__frozen__","inspect":inspect}
  exec(compile(c,"<pinned_context_parents>","exec"),o)
  RESULTS[horizon]=o["main"]()
RESULTS={}
if __name__=="__main__":
 main();print(json.dumps(RESULTS,indent=2))
