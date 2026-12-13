from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from itertools import groupby
import json,re,sys,zipfile
B=100_000_000
def hit(x):return 1 if x>=B else -1 if x<=-B else 0
def extremes(s,g):
    out=set()
    for a in (sorted(g),sorted(g,reverse=True)):
       t=s
       for z in a:
          t+=z;y=hit(t)
          if y:out.add(y);break
       else:out.add(0)
    return out
def exhaustive(s,g):
    out=set()
    # A visited subset has identical current balance for every surviving ordering.
    S={((1<<len(g))-1,s)}
    seen=set()
    while S:
        j,t=S.pop()
        if j in seen:continue
        seen.add(j)
        if j==0:out.add(0);continue
        for i,z in enumerate(g):
            if (j>>i)&1:
                h=hit(t+z)
                if h:out.add(h)
                else:S.add((j^(1<<i),t+z))
    return out
def compact(s,g):
    up=s+sum(z for z in g if z>0)>=B
    dn=s+sum(z for z in g if z<0)<=-B
    s1=s+sum(g)
    return ({1} if up else set())|({-1} if dn else set())|({0} if not(up and dn) and not hit(s1) else set())
def verdict(G,ref,ct):
    s=0;O=set()
    for t,g in G:
        v=compact(s,g)
        if ref:
            if len(g)<=12:
                w=exhaustive(s,g);ct['compared_small_groups']+=1
                assert v==w or v=={-1,1} and w in ({-1,1},{-1,0,1})
            else:
                w=extremes(s,g);ct['compared_large_groups']+=1
                assert v==w
        if {-1,1}<=v:return 'ambiguous'
        for y in v-{0}:O.add((t,y))
        if len(O)>1:return 'ambiguous'
        if 0 not in v:
            return 'positive' if next(iter(O))[1]>0 else 'negative'
        s+=sum(g)
    return 'ambiguous' if O else 'none'
def main(path):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()=="d5f1de6ce4435c11a24b19265e83640ecc8a02c594c6883258a5c80acfdcb2c1"
    C=Counter();K=Counter()
    with zipfile.ZipFile(path) as a:
        assert a.testzip() is None
        M=json.loads(a.read("manifest.json")); assert len(M)==105
        files=sorted(x for x in a.namelist() if re.fullmatch(r'windows/20(19|20|21)\d{4}T\d{2}\.json',x))
        assert len(files)==37
        for f in files:
            k=Path(f).stem;raw=a.read(f);assert sha256(raw).hexdigest()==M[k]['sha256']
            d=json.loads(raw,parse_float=Decimal)
            assert all(len(z)==4 and z[2] and Decimal(z[3])>0 for z in d)
            assert len(d)==len(set(z[0] for z in d))==M[k]['rows'] and [z[1] for z in d]==sorted(z[1] for z in d)
            amounts=[(x[1],Decimal(x[2])*B) for x in d]
            if any(q!=q.to_integral_value() for t,q in amounts):
                C['nonintegral_window']+=1;continue
            groups=[(t,[int(x[1]) for x in group]) for t,group in groupby(amounts,key=lambda x:x[0])]
            C['records']+=len(d);C['groups']+=len(groups);C['ties']+=sum(len(v)>1 for _,v in groups);C['max_group']=max(C['max_group'],max(len(v) for _,v in groups))
            z=verdict(groups,True,C);assert z==verdict(groups,False,C)
            y={-1:'negative',0:'none',1:'positive'}[hit(sum(int(x[1]) for x in amounts))]
            K[z+'__'+y]+=1;C['verdict_'+z]+=1
            if z!='ambiguous':
                C['sign_comparable']+=1
                if z!=y:C['changed_vs_terminal']+=1
    print(json.dumps(dict(metrics=C,cross_table=K),indent=2))
if __name__=="__main__":main(sys.argv[1])