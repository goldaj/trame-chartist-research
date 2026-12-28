import sys,json
import evaluate as a
x,d,_=a.read(sys.argv[1:]);c=d[:,:,0];checks=0;z=0
for t in range(34,len(x)-1):
    op=[d[i,t,3]/c[i,t-1]-1 for i in range(4)];gap=[(min(0,q),q,max(0,q)) for q in op];z+=sum(q==0 for q in op)
    for g in range(4):
        _,l,h,_,_=a.state(gap,g)
        assert l==0 and h==(3 if op[g]>0 else sum(op[i]<0 for i in range(4) if i!=g))
        checks+=1
print(json.dumps(dict(checks=checks,zero_open_gap=z)))
