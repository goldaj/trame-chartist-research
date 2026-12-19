from decimal import Decimal
from pathlib import Path
from datetime import datetime
from collections import Counter
import json,hashlib,sys
D=Decimal
def dt(s):return int(datetime.fromisoformat(s+"+00:00").timestamp())
a=dt("2018-10-01T00:00:00");e=a+3*86400
def token(bars,anchor,skip):
    lo=anchor*D(".998");hi=anchor*D("1.002")
    for o,h,l,c,v in bars:
        if skip and v==0:continue
        if o>=hi:return "U"
        if o<=lo:return "D"
        u=h>=hi; d=l<=lo
        if u and d:return "?"
        if u:return "U"
        if d:return "D"
    return "N"
def compare(V,off):
    first=next((x for x in V if x[-1]>0),None)
    if first is None:return ["sans_echange"]*4
    return [token(V,V[0][0],False),token(V,off,False),token(V,first[0],True),token(V,V[0][0],True)]
assert compare([tuple(map(D,z)) for z in [(100,100,100,100,0),(101,101,101,101,1)]],D(101))==["U","D","N","U"]
assert compare([tuple(map(D,z)) for z in [(100,101,99,100,1)]],D(100))==["?"]*4
files=[("am","c8d63988727e186e3ecc417fc9fc773e4a6c25bdb1f0ed6f7cfdd2030d565c62"),("pm","851b9ca5224e61fd932d3e86fe5fa5158397eba818b3a6f91a555f052b15949c"),
       ("00","d2923b2ec3f59c98c1e9e44fd22d83bf4eaa7cdfe73e8ec0b26035fb3c2146cf"),("01","f28b78139e4644db4e3bc0a28568756e3511b102fec8cb73fd666f26958ee158"),
       ("02","facae6772f00367c3abafeb726446a0ecb5c2b22f073a4d121ec7f1d0e54e90c"),("03","087a59ac3754d07641381ca0b379dce5c4f193b9159973727e42b3048dcbd31a")]
M={}
for i,(k,h) in enumerate(files):
    p=Path(sys.argv[1 if i<2 else 2])/(k+".json");b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    rows=json.loads(b)["data"];assert rows["pair"]=="BTC/USD"
    assert [int(r["timestamp"]) for r in rows["ohlc"]]==list(range(a+i*43200,a+(i+1)*43200,60))
    for r in rows["ohlc"]:
        q=tuple(D(str(r[t])) for t in ("open","high","low","close","volume"));o,x,l,c,v=q
        assert all(z.is_finite() for z in q) and 0<l<=min(o,c)<=max(o,c)<=x and v>=0
        M[int(r["timestamp"])]=q
N=Path(sys.argv[3]).read_bytes();assert hashlib.sha256(N).hexdigest()=="afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025"
H=json.loads(N)["data"];assert H["pair"]=="BTC/USD"
OH={int(r["timestamp"]):D(r["open"]) for r in H["ohlc"]}
states=[Counter() for _ in range(4)]; trans=[Counter() for _ in range(3)]
zero=sum(v[-1]==0 for v in M.values()); nonflat=sum(v[-1]==0 and len(set(v[:4]))>1 for v in M.values())
starts=0; mismatches=0; n=0
for t in range(a,e,3600):
    V=[M[j] for j in range(t,t+3600,60)]; starts+=V[0][-1]==0; mismatches+=V[0][0]!=OH[t];n+=1
    s=compare(V,OH[t])
    for k,j in enumerate(s):
        states[k][j]+=1
        if k and j!=s[0]:trans[k-1][s[0]+"->"+j]+=1
print(json.dumps({"hours":n,"minutes":len(M),"zero_minutes":zero,"nonflat_zero":nonflat,"zero_opening_minutes":starts,
 "different_H1_opens":mismatches,"state_order":["cellulaire","H1","premier_positif_masque","cellulaire_masque"],"states":states,"transitions_vs_cell":trans},indent=2))
