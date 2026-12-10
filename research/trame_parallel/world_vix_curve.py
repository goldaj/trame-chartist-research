"""Term structure of implied volatility on bounded historical close series."""
import csv,io,json,sys
from collections import defaultdict,Counter
from hashlib import sha256
from pathlib import Path
PINS={"VIXCLS":"12c41074c6ddbac7c8ded2b7894947821765933abf9acd035a7ef8cfc25ecd57",
      "VXVCLS":"66dfb34f4d37ac9ae782431e52b108751935e81ccdc2318e57f2bfa7723336e4"}
def read(base,k):
    src=(base/(k+".csv")).read_bytes();assert sha256(src).hexdigest()==PINS[k]
    ans={}
    for x in csv.DictReader(io.StringIO(src.decode())):
        d=x["observation_date"];assert "2012-01-01"<=d<="2021-12-31"
        v=x[k]
        if v and v!=".":
            assert d not in ans and float(v)>0
            ans[d]=float(v)
    return ans
def main(base):
    a=read(base,"VIXCLS");b=read(base,"VXVCLS");m={k:defaultdict(Counter) for k in ("freq","level","level_change")}
    out=defaultdict(Counter)
    ntrain=ntest=0;prev=None
    for d in sorted(a.keys()&b.keys()):
        v=a[d];inv=v>b[d]
        if prev is None:prev=(v,inv);continue
        bins=int(v>=16)+int(v>24);move=int(v>prev[0])-int(v<prev[0])
        inputs=dict(freq=(),level=(bins,),level_change=(bins,move))
        if d<"2017":
            ntrain+=1
            for k,inp in inputs.items():m[k][inp][inv]+=1
        else:
            ntest+=1
            guess={k:m[k][inp][True]>m[k][inp][False] for k,inp in inputs.items()}
            guess.update(last=prev[1],vixgt24=v>24)
            for k,z in guess.items():out[k][(inv,z)]+=1
        prev=v,inv
    def tab(x):
        n1=x[True,True]+x[True,False];n0=x[False,True]+x[False,False]
        return dict(n_inverted=n1,tp=x[True,True],fp=x[False,True],exact=x[True,True]+x[False,False],
            ba=.5*(x[True,True]/n1+x[False,False]/n0))
    print(json.dumps(dict(pins=PINS,n30=len(a),n90=len(b),train=ntrain,test=ntest,
      scores={k:tab(c) for k,c in out.items()}),sort_keys=True,indent=2))
if __name__=="__main__":main(Path(sys.argv[1]))
