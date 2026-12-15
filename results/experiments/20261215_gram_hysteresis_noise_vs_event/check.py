from itertools import product
from collections import Counter
import json
def run(x,mode):
    sign=-1;age=0;last=0;em=[];st=[]
    for i,v in enumerate(x):
        old=sign
        if mode=='instant':
            sign=0 if abs(v)<2 else (1 if v>0 else -1)
        elif mode=='hold':
            if abs(v)==2:sign=1 if v>0 else -1
        else:
            if v:sign=1 if v>0 else -1
        if age and old!=sign:em.append((i,old,age));last=old;age=0
        age+=1
        if age==4:em.append((i,sign,age));last=sign;age=0
        st.append((sign,age,last))
    return em,st
def check(mode):
    count=Counter();report={}
    for word in product(range(-2,3),repeat=7):
        a,b=run(word,mode);n=len(word);count['words']+=1;count['emissions']+=len(a)
        key=tuple(i for i,s,l in a)
        for t in (2,4):assert run(word[:t],mode)[0]==[z for z in a if z[0]<t]
        for i,k in enumerate(word):
            if k==0:continue
            span='weak' if abs(k)==1 else 'strong'
            flips=word[:i]+(-k,)+word[i+1:];aa,bb=run(flips,mode)
            count[span+'_mutations']+=1
            ch=key!=tuple(j for j,s,d in aa)
            count[span+'_changed_boundaries']+=ch
            count[span+'_changed_tokens_or_final_state']+=a!=aa or bb[-1]!=b[-1]
            count[span+'_changed_state_at_mutation']+=b[i]!=bb[i]
            if i+1<n:
                count[span+'_next_available']+=1
                count[span+'_changed_state_one_later']+=b[i+1]!=bb[i+1]
            if mode!='raw':
                if abs(k)==1: assert (a,b)==(aa,bb)
                else: assert b[i][0]!=bb[i][0]
        if mode!='raw':
            raw_state=run(word,'raw')[1]
            for i in range(1,n):
                if abs(word[i])==1 and raw_state[i][0]!=raw_state[i-1][0]:
                    count['raw_weak_switches']+=1
                    count['raw_weak_switches_not_reproduced']+=b[i][0]!=raw_state[i][0] or b[i-1][0]!=raw_state[i-1][0]
    return dict(count)
print(json.dumps({k:check(k) for k in ('raw','hold','instant')},indent=2))
