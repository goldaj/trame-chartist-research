import itertools,json
from collections import defaultdict
def parse(x):
    s=0;ans=[]
    for a in x:
        s=s+a if a else s-(s>0)+(s<0)
        if abs(s)==2:
            ans.append(s//2)
            s=0
        else:ans.append(0)
    return tuple(ans)
def main():
    a,b=(1,1,0),(1,0,1)
    assert sorted(a)==sorted(b) and parse(a)!=(0,)*3 and parse(b)==(0,)*3
    classes=defaultdict(set); nonzero=0
    for x in itertools.product((-1,0,1),repeat=8):
        out=parse(x);nonzero+=any(out)
        assert parse(tuple(-a for a in x))==tuple(-a for a in out)
        for k in range(9):assert parse(x[:k])==out[:k]
        classes[tuple(sorted(x))].add(tuple(z for z in out if z))
    print(json.dumps(dict(words=3**8,histograms=len(classes),split_histo_classes=sum(len(v)>1 for v in classes.values()),ever_emit=nonzero,market_test=False)))
if __name__=='__main__':main()
