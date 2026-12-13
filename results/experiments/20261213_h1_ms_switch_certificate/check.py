import csv, hashlib, io, itertools, json, pathlib, sys, zipfile
from collections import Counter
def classify(p,n,prev,k):
    states=[]
    for z in prev:
        if p and n:
            lo,hi=1,2
        else:
            lo=hi=int(z != bool(p))
        states.extend((lo>=k,hi>=k))
    return 'yes' if all(states) else 'no' if not any(states) else 'unknown'
def switches(a,prev):
    return sum(x!=y for x,y in zip([prev]+a,a))
for m in range(1,8):
    by={}
    for tup in itertools.product((False,True),repeat=m):
        by.setdefault(sum(tup),[]).append(list(tup))
    for p,aa in by.items():
        for prev in [(True,),(False,),(True,False)]:
            for k in (1,2):
                v=[switches(a,z)>=k for a in aa for z in prev]
                assert classify(p,m-p,prev,k)==('yes' if all(v) else 'no' if not any(v) else 'unknown')
q=pathlib.Path(sys.argv[1])
digest=hashlib.sha256(q.read_bytes()).hexdigest()
assert digest==pathlib.Path(str(q)+'.CHECKSUM').read_text().split()[0]
count=Counter()
last_id=None
last_ms=None
prev=None
with zipfile.ZipFile(q) as z, z.open(z.namelist()[0]) as stream:
    rows=csv.reader(io.TextIOWrapper(stream))
    for ms,g in itertools.groupby(rows,key=lambda a:int(a[4])):
        assert 1635724800000<=ms<1635811200000
        assert last_ms is None or ms>last_ms
        last_ms=ms
        signs=[]
        for row in g:
            j=int(row[0]); assert last_id is None or j==last_id+1
            last_id=j
            assert row[5] in ('True','False')
            signs.append(row[5]=='False')
        p=sum(signs);n=len(signs)-p
        count['groups']+=1
        count['trades']+=len(signs)
        if prev is not None:
            count['eligible']+=1
            count['mixed']+=int(bool(p and n))
            pred=prev[-1]
            candidates=tuple(set(prev))
            for k in (1,2):
                truth=switches(signs,pred)>=k
                for tag,hh in [('id',(pred,)),('set',candidates)]:
                    a=classify(p,n,hh,k)
                    assert a=='unknown' or (a=='yes')==truth
                    count[f'{tag}{k}_{a}']+=1
                tie=int(pred!=bool(p))+int(bool(p and n))
                count[f'tie{k}_mismatch']+=int((tie>=k)!=truth)
                count[f'truth{k}']+=int(truth)
        prev=signs
print(json.dumps({'sha256':digest,**count},sort_keys=True))
