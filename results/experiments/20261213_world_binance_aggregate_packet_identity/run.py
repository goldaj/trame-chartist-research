import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
from decimal import Decimal
def qty(x):
    v=Decimal(x)*10**8
    assert v==v.to_integral_value()
    return int(v)
def group(chunk,a):
    aid,price,amount,start,end,ts,side,_=a
    return (len(chunk)==int(end)-int(start)+1 and all(int(row[0])==int(start)+i for i,row in enumerate(chunk)),
      all(Decimal(row[1])==Decimal(price) for row in chunk),
      sum(qty(row[2]) for row in chunk)==qty(amount),
      all(row[4]==ts for row in chunk),all(row[5]==side for row in chunk))
A=['0','1','2','7','8','99','true','true']
W=[['7','1','1','1','99','true','true'],['8','1','1','1','99','true','true']]
assert all(group(W,A))
for j,k in [(4,3),(5,4)]:
    w=[x.copy() for x in W];w[1][j]='100' if j==4 else 'false'
    g=group(w,A);assert not g[k] and g[2] and sum(g)==4
def load(path,pin):
    p=Path(path); assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
    with zipfile.ZipFile(p) as z:
        with z.open(z.namelist()[0]) as m:yield from csv.reader(io.TextIOWrapper(m))
def run(raw,agg):
    U=iter(load(raw,'fb085805c16d20afbfc90a8a8e311c121ff9e23610833aa55e0bdb727f6494fb'))
    V=load(agg,'c3df0633afde76b37bfd160e76cb752612d3095b5a04ffd31802c41cfb2db166')
    fail=[0]*5; n=multi=max_span=total=gaps=0;prev=None
    for a in V:
        lo,hi=int(a[3]),int(a[4])
        assert lo>=0 and 1<=hi-lo+1<=100000 and a[6].lower() in ('true','false')
        if prev is not None:gaps+=int(lo!=prev+1)
        prev=hi;s=hi-lo+1
        w=[next(U) for _ in range(s)]
        fail=[f+int(not good) for f,good in zip(fail,group(w,a))]
        n+=1;multi+=int(s>1);max_span=max(max_span,s);total+=s
    print(json.dumps(dict(packets=n,native_consumed=total,multirow=multi,max_span=max_span,packet_gaps=gaps,
      fail=dict(zip(['range','price','quantity','timestamp','taker_side'],fail)),raw_unassigned=sum(1 for _ in U)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
