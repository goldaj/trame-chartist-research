"""A causal word with three equal compositions but inequivalent forms."""
from itertools import product, permutations
import json


def evaluate(word,k):
    w=k//3
    a,b,c=(word[i:i+w] for i in range(0,k,w))
    same=sorted(a)==sorted(b)==sorted(c)
    order=len({a,b,c})==3
    orient=len({min(s,s[::-1]) for s in (a,b,c)})==3
    return same, same and order, same and orient


def stop(word):
    for k in (9,12):
        if len(word)>=k and evaluate(word,k)[2]:
            return k
    return 0


def main():
    a,b="ABCBCACAB","ABCABCCAB"
    assert evaluate(a,9)==(True,True,True)
    assert evaluate(b,9)==(True,False,False)
    assert (sorted(a),a[0],a[-1])==(sorted(b),b[0],b[-1])
    counts={9:[0,0,0,0],12:[0,0,0,0]}; witness=None
    for tup in product("ABC",repeat=12):
        s=''.join(tup)
        for k in (9,12):
            cols=evaluate(s,k)
            for i,val in enumerate(cols):
                counts[k][i]+=int(val)
            counts[k][3]+=int(stop(s)==k)
            if k==9:
                alias=cols[0] and len({s[1],s[4],s[7]})==3
                assert cols[2]==alias
            elif cols[2] and stop(s)==12 and len({s[1:3],s[5:7],s[9:11]})!=3 and witness is None:
                witness=s
    assert witness is not None
    for s in (a,b,witness):
        for p in permutations("ABC"):
            assert stop(s)==stop(s.translate(str.maketrans("ABC","".join(p))))
        k=stop(s)
        if k:
            for x in product("ABC",repeat=12-k):
                assert stop(s[:k]+''.join(x))==k
    print(json.dumps(dict(window_count=3**12,columns=["same_histogram","distinct_order",
                 "distinct_mod_reverse","first_close"],counts=counts,width_four_witness=witness,
                 witness_middle_pairs=[witness[j:j+2] for j in (1,5,9)]),indent=2))


if __name__=="__main__":
    main()
