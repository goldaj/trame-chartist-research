from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="4c4f477cbea2662b4da37e397dcf837ebc9bfe07"
s=parent.decode()
start=s.rindex(" out={}\n for year")
s=s[:start]+''' D=h;q=pred["stable"]; td=p>thr;ed=q>thr;diff=test&avail&(td!=ed);indices=np.flatnonzero(diff)
 def route(answers,cap,n):
  out=p.copy();hist=np.zeros(len(t),bool);age=np.zeros(len(t),int)
  for j in indices:
   slots=indices[np.searchsorted(indices,j)-min(7,np.searchsorted(indices,j)):np.searchsorted(indices,j)]
   if cap is not None:slots=slots[t[slots]>=t[j]-cap*D]
   if len(slots)<n:continue
   assert slots[-1]<j and t[slots[-1]]<=t[j]-D
   hist[j]=True;age[j]=int((t[j]-t[slots[0]])//D)
   if (ed[slots]==answers[slots]).sum()*2>len(slots):out[j]=q[j]
  return out,hist,age
 arms={k:route(y,cap,n) for k,cap,n in [("count7",None,7),("cal3",28,3),("cal7",28,7)]}
 j=indices[len(indices)//2];m=y.copy();m[j]=~m[j]
 for k,cap,n in [("count7",None,7),("cal3",28,3),("cal7",28,7)]:
  np.testing.assert_array_equal(arms[k][0][:j+1],route(m,cap,n)[0][:j+1])
 out={}
 for yr in (2020,2021):
  sel=(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=td[sel]; basegood=ref==yy
  ba=lambda good:50*float(good[yy].mean()+good[~yy].mean())
  oracle=ba(basegood|diff[sel])
  detail={}
  for k,(b,hist,age) in arms.items():
   pp=b[sel];g=(pp>th)==yy;chg=(pp>th)!=ref;ages=age[sel&hist]
   detail[k]=dict(ba=ba(g),brier=float(np.square(pp-yy).mean()),coverage=int(len(ages)),
     median_age=float(np.median(ages)) if len(ages) else None,
     max_age=int(ages.max()) if len(ages) else None,repairs=int((chg&g).sum()),harms=int((chg&~g).sum()))
  out[yr]=dict(n=int(sel.sum()),native=ba(basegood),n_disagree=int(diff[sel].sum()),oracle=oracle,arms=detail)
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
'''
exec(compile(s,"<pinned_D1_feedback_parent>","exec"),{"__name__":"__main__"})
