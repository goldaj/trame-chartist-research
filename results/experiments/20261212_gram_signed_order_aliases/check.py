from itertools import permutations, groupby
from collections import defaultdict
MULTI=(-2,-1,-1,0,0,1,1,2)
def token(word):
    u=v=0
    for i,a in enumerate(word):
        for b in word[i+1:]:
            if a*b<0:
                sign=1 if b>0 else -1
                u+=sign
                v+=sign*min(abs(a),abs(b))
    return u,v
def sgn(a):return 1 if a>0 else -1
def run():
    full=sorted(set(permutations(MULTI)))
    dense=sorted(set(tuple(x for x in w if x) for w in full))
    for label,words in (('full',full),('dense',dense)):
        bins=defaultdict(list)
        for word in words:
            a,b=token(word)
            assert token(word[::-1])==(-a,-b)
            assert token(tuple(-x for x in word))==(-a,-b)
            assert token(tuple(-x for x in word[::-1]))==(a,b)
            ident=tuple(x for x in word if x)
            suffix=list(list(g) for k,g in groupby(ident,sgn))[-1]
            bins[a,b].append((sgn(suffix[0]),len(suffix),word,ident))
        print(label,len(words),len(bins))
        for field in (0,1):
            b=[v for v in bins.values() if len(set(z[field] for z in v))>1]
            print('ambiguity',field,len(b),sum(map(len,b)))
        print('one_dense_only',sum(len(set(z[3] for z in v))==1 for v in bins.values()))
        print('max signature fiber',max(map(len,bins.values())))
        if label=='dense':
            for k,v in sorted(bins.items()):
                if len({z[0] for z in v})>1:
                    print('witness',k,next(z[2] for z in v if z[0]<0),next(z[2] for z in v if z[0]>0))
                    break
if __name__=='__main__':run()
