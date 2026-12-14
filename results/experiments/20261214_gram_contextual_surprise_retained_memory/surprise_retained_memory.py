from collections import Counter
import random,json
ALPHABET=range(3)
def stats(p):
    C=Counter(p)
    T=Counter(zip(p,p[1:]))
    prev=p[-1]
    ctx=sum(T[prev,k] for k in ALPHABET)
    return C,T,ctx

def fire(p,a):
    if not p:return False
    C,T,ctx=stats(p)
    return ctx>=3 and 2*(T[p[-1],a]+1)*(len(p)+3)<=(C[a]+1)*(ctx+3)

def parse(word,reset):
    out=[]
    start=0
    for i,a in enumerate(word):
        p=word[max(start,i-8):i]
        if fire(p,a):
            out.append(i+1)
            if reset:start=i+1
    return tuple(out)

def words(kind,rng):
    for _ in range(8192):
        if kind=="iid":
            yield tuple(rng.randrange(3) for _ in range(48))
        else:
            w=[rng.randrange(3)]
            for i in range(1,48):
                if kind=="switch" and i>=24:a=(w[-1]+1)%3
                else:a=w[-1] if rng.random()<.8 else rng.randrange(3)
                w.append(a)
            yield tuple(w)

def run():
    out={}
    for i,k in enumerate(("iid","persistent","switch")):
        m=Counter()
        for j,w in enumerate(words(k,random.Random(20261214+i))):
            a=parse(w,False)
            b=parse(w,True)
            assert a[:1]==b[:1]
            if j<64:
                new=tuple((a+1)%3 for a in w)
                for reset,x in ((False,a),(True,b)):
                    assert x==parse(new,reset)
                    for n in (8,16,24,32,40):
                        assert tuple(i for i in x if i<=n)==parse(w[:n],reset)
            A=set(a);B=set(b)
            m["words"]+=1
            m["with_any"]+=int(bool(a))
            m["carry_emissions"]+=len(a)
            m["reset_emissions"]+=len(b)
            m["carry_close_pairs"]+=sum(v-u<=2 for u,v in zip(a,a[1:]))
            m["reset_close_pairs"]+=sum(v-u<=2 for u,v in zip(b,b[1:]))
            m["carry_only"]+=len(A-B)
            m["reset_only"]+=len(B-A)
            m["shared"]+=len(A&B)
            m["carry_post_switch_7"]+=sum(25<=v<=31 for v in a)
            m["reset_post_switch_7"]+=sum(25<=v<=31 for v in b)
        assert m["carry_emissions"]==m["carry_only"]+m["shared"]
        assert m["reset_emissions"]==m["reset_only"]+m["shared"]
        out[k]=dict(m)
    return out
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
