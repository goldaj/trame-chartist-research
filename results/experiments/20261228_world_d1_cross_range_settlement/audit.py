import sys,json
import evaluate as a
x,d,_=a.read(sys.argv[1:]);c=d[:,:,0];checks=0;bad=0;groups={}
for t in range(34,len(x)-1):
    f=[(d[i,t,2]/c[i,t-1]-1,c[i,t]/c[i,t-1]-1,d[i,t,1]/c[i,t-1]-1) for i in range(4)]
    common=max(z[0] for z in f)<=min(z[2] for z in f)
    for g in range(4):
        rank,out,inside,inv,invinside=a.state(f,g);bad+=abs(out)!=3-inside
        assert not common or abs(out)==3-inside
        key=(g,int(f[g][1]>0),sum(f[i][1]>0 for i in range(4) if i!=g),inside);groups.setdefault(key,set()).add(out);checks+=1
print(json.dumps(dict(checks=checks,abs_out_not_equal_to_3_minus_inside=bad,conditional_groups=len(groups),ambiguous_groups=sum(len(v)>1 for v in groups.values()))))
