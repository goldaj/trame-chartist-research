from itertools import product
from collections import Counter
import json
def run():
    out=Counter();seen={};coll=None
    for z in product('01',repeat=12):
        w=''.join(z);stock=0;contests=0;token=None;hist=Counter()
        for i in range(2,len(w)):
            a,b,c=w[i-2:i+1]
            hist[a+b+c]+=1
            if a!=b:stock+=1 if b==c else -1;contests+=1
            assert stock==hist['011']+hist['100']-hist['010']-hist['101']
            assert contests==sum(hist[q] for q in ('011','100','010','101'))
            if token is None and contests>=4 and abs(stock)>=2:token=(i+1, 1 if stock>0 else -1)
        vote=0 if stock==0 else (1 if stock>0 else -1)
        out['words']+=1
        out['cut']+=token is not None
        out['terminal_decided']+=vote!=0
        out['cut_sign_disagrees_terminal']+=token is not None and vote!=0 and token[1]!=vote
        out['cut_but_terminal_neutral']+=token is not None and vote==0
        key=(w.count('1'),contests,stock,tuple(sorted(hist.items())))
        if key in seen and seen[key][1]!=token:
            out['seen_terminal_alias']+=1
            if coll is None:coll=dict(a=seen[key],b=(w,token),terminal_key=key)
        else:seen.setdefault(key,(w,token))
    return dict(counts=out,fixture=coll)
if __name__=='__main__':print(json.dumps(run(),indent=2))
