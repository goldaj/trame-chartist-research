from valid_two_barrier_reentry_market import load,emit
from pathlib import Path
import numpy as np,json,sys
def solve(P,b,e):
    n=len(P)
    S={k:np.full(n,k==0,bool) for k in (-2,-1,0,1,2)}
    births=np.zeros(n,dtype='int16');both_t=births.copy();up=np.zeros(n,bool);dn=up.copy()
    for col in P.T:
        l=col-e;h=col+e
        neg=l<=-b;pos=h>=b;mid=(l<b)&(h>-b)
        close_up=S[-2]&(l<=0);close_down=S[2]&(h>=0)
        births+=close_up.astype('int16')+close_down.astype('int16')
        both_t+=(close_up&close_down)
        up|=close_up;dn|=close_down
        # first side is sign of the state, so -2 means lower barrier then upper.
        S={0:S[0]&mid,
           -1:(S[0]&neg)|(S[-1]&(l<b)),
            1:(S[0]&pos)|(S[1]&(h>-b)),
           -2:(S[-1]&pos)|(S[-2]&(h>0)),
            2:(S[1]&neg)|(S[2]&(l<0))}
    open_=np.logical_or.reduce(list(S.values()))
    cert=~open_
    unique_time=(births-both_t)==1
    assert np.all(~cert|(up|dn))
    return dict(possible=int((up|dn).sum()),certain=int(cert.sum()),certain_sign=int((cert&(up^dn)).sum()),
                certain_time=int((cert&unique_time).sum()),certain_signature=int((cert&(births==1)).sum()),
                ambiguous_sign_when_certain=int((cert&up&dn).sum()))
def run(p):
    _,P=load(p,2021);o={}
    for b in (10,25):
        d={str(e):solve(P,b,e) for e in (0,1,2)}
        _,a=emit(P,b,1)
        assert d['0']['possible']==d['0']['certain_signature']==int((a>0).sum())
        assert d['2']['certain']<=d['1']['certain']<=d['0']['certain']<=d['1']['possible']<=d['2']['possible']
        o[str(b)]=d
    return dict(hours=len(P),thresholds=o)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
