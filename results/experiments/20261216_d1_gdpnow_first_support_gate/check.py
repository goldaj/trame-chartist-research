from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
H=3600;DAY=24*H
E=lambda x:int(np.datetime64(x,"s").astype("int64"))
stop=E("2022-01-01")
c,a=B["read"]("H1",Path("input"),H); before=c<stop;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a);assert h==DAY
o=t-h;assert (o%DAY==0).all()
M=ok&valid&(o>=E("2021-10-01"))&(t<stop)
d=o[M];u=y[M];base=p[M]>thr[M];good=base==u
w=np.where(u,50/u.sum(),50/(~u).sum())
rows=[["2021-10-27",-0.3378],["2021-11-01",1.5591],["2021-12-07",-1.1011],["2021-12-09",0.0842],["2021-12-15",-1.7519],["2021-12-16",0.1902],["2021-12-23",0.4807]]
days=np.array([E(x[0]) for x in rows]);directions=np.array([x[1]>0 for x in rows])
out={"n":len(d),"event_editions":len(rows),"TWIN":float(w@good)}
for delay in (2,3):
 ix,found=B["exact"](days+delay*DAY,d)
 for inverse in (False,True):
  pred=np.where(found,directions[ix]^inverse,base)
  delta=(pred==u).astype(int)-good
  S=dict(eligible=int(found.sum()),changed=int((pred!=base).sum()),correction=int((delta==1).sum()),harm=int((delta==-1).sum()),ba=float(w@(pred==u)),retrospective_oracle=float(w@(good|found)))
  out[f"D{delay}_"+("inverse" if inverse else "same")]=S
print(json.dumps(out,indent=2))
