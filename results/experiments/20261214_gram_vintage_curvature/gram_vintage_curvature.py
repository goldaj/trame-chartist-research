from itertools import product
from collections import Counter
import json
def s(x):return (x>0)-(x<0)
def token(p,b):
    if b is None or any(x is None for x in b):return None
    a0,a1=p;b0,b1,b2=b
    now=b2-2*b1+b0
    contamination=2*(b1-a1)-(b0-a0)
    naive=b2-2*a1+a0
    assert now+contamination==naive
    return now,contamination,naive
def run():
    counts=Counter();examples={};seen={}
    for growth,g2,r0,r1 in product(range(1,6),range(1,6),range(-2,3),range(-2,3)):
        old=(0,growth);new=(r0,growth+r1,growth+r1+g2)
        a,c,n=token(old,new);rising=new[0]<new[1]<new[2]
        assert token(old,None) is None and token(old,(new[0],new[1],None)) is None and token(old,(None,new[1],new[2])) is None
        counts['examples']+=1
        counts['rising_both_editions']+=rising
        counts['sign_change']+=s(a)!=s(n)
        counts['strict_reversal_rising']+=rising and a*n<0
        if rising:
            k=(old,new[-1],n);u=seen.setdefault(k,(old,new,a))
            if a*n<0:examples.setdefault('reverse_while_rising',dict(old=old,new=new,actual=a,naive=n,contamination=c))
            if a*u[2]<0:examples.setdefault('raccord_collision',dict(same_old=old,same_fresh=new[-1],first=u,other=(old,new,a),naive=n))
    assert len(examples)==2
    return dict(counts=counts,examples=examples)
if __name__=='__main__':print(json.dumps(run(),indent=2))
