"""Finite lexicon, causal longest prefix, explicit availability and no tail flush."""
import itertools,json
from collections import Counter
ALPHABET=tuple(range(4))
DEFAULT=((0,1),(0,1,2),(1,3),(2,0),(2,0,3),(3,3),(3,3,1))
def vocab(entries):
    words={tuple(x) for x in entries}|{(i,) for i in ALPHABET}
    proper={v[:i] for v in words for i in range(1,len(v))}
    return words,proper
def parse(x,entries=DEFAULT,short=False):
    words,proper=vocab(entries); buf=(); left=0; answer=[]
    for j,c in enumerate(x,1):
        buf+=(int(c),)
        while buf:
            if buf in proper and not (short and len(buf)>1 and buf in words):break
            n=len(buf)
            while buf[:n] not in words:n-=1
            right=left+n
            answer.append((left,right,j,buf[:n]))
            left=right;buf=buf[n:]
    return tuple(answer)
def learn(parts,k2=6,k3=6,metric="count"):
    counts=[Counter() for _ in range(4)]
    for v in parts:
        w=tuple(int(x) for x in v)
        for k in (1,2,3):counts[k].update(zip(*(w[j:] for j in range(k))))
    def rank(k):
        n=sum(counts[k].values())
        def key(w):
            p=1
            for z in w:p*=max(1,counts[1][(z,)])
            score=counts[k][w] if metric=="count" else counts[k][w]*(sum(counts[1].values())**k)/(n*p)
            return (-score,w)
        return sorted(counts[k],key=key)
    return tuple(rank(2)[:k2]+rank(3)[:k3])
def run():
    delay=Counter();top=[];issued=0;cut_diffs=0
    for w in itertools.product(ALPHABET,repeat=8):
        a=parse(w);b=parse(w,short=True)
        for t in range(9):assert tuple(z for z in a if z[2]<=t)==parse(w[:t])
        delay.update(v[2]-v[1] for v in a)
        issued+=len(a);cut_diffs+=tuple(v[1] for v in a)!=tuple(v[1] for v in b)
    a=parse((0,1));b=parse((0,1,0));c=parse((0,1,2))
    assert a==() and b[0]==(0,2,3,(0,1)) and c[0]==(0,3,3,(0,1,2))
    print(json.dumps(dict(words=4**8,issued=issued,delay=delay,different_short_boundaries=cut_diffs,fixture=[a,b,c]),sort_keys=True,indent=2))
if __name__=="__main__":run()
