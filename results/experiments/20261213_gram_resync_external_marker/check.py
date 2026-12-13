from itertools import product
from collections import Counter
import json
def parse(x,t,kind,phase):
    mode=par=0;out=[];states=[];p=None
    for j,k in zip(t,x):
        cause=None
        par ^= k==1
        internal=k==p==2 and kind=="int"
        external=kind in ("ext","overlay") and isinstance(j,int) and j>=1 and j%9==phase
        if internal or (external and kind=="ext"):
            cause=2 if internal else 3
            mode=par=0
        else:
            if k==p==mode:
                cause=mode
                mode,par=par,0
            if external:cause=3
        out.append(cause);states.append((mode,par,k));p=k
    return out,states
def main():
    clean=tuple(range(8));dirty=(0,1,1.5,2,3,4,5,6,7)
    R={};checks=0
    for kind in ("base","int","ext","overlay"):
        m=Counter()
        for x in product(range(3),repeat=8):
            z=x[:2]+(2,)+x[2:]
            for phase in range(9):
                a,A=parse(x,clean,kind,phase);b,B=parse(z,dirty,kind,phase)
                for k in (2,4,6,8):
                    assert parse(x[:k],clean[:k],kind,phase)==(a[:k],A[:k]);checks+=1
                tag=2 if kind=="int" else 3
                g=next((i for i in range(3,8) if a[i]==tag),8)
                m["cases"]+=1
                m["valid_anchors"]+=sum(c==tag for c in a)
                m["dirty_anchors"]+=sum(c==tag for c in b)
                m["words_with_anchor"]+=g<8
                if g<8:
                    m["state_diff_at_marker"]+=A[g]!=B[g+1]
                    if kind in ("ext","int"):
                        assert A[g]==B[g+1] and a[g:]==b[g+1:]
                for i in range(2,8):
                    reg="no_anchor" if g==8 else ("before" if i<g else "after")
                    m[reg+"_positions"]+=1
                    m[reg+"_typed_diff"]+=a[i]!=b[i+1]
                    m[reg+"_boundary_diff"]+=(a[i] is None)!=(b[i+1] is None)
                    m["base_boundaries"]+=a[i] is not None
                    m["insert_boundaries"]+=b[i+1] is not None
        R[kind]=dict(m)
    assert R["int"]["valid_anchors"]==R["ext"]["valid_anchors"]==R["overlay"]["valid_anchors"]
    assert R["ext"]["valid_anchors"]==R["ext"]["dirty_anchors"]
    print(json.dumps(dict(metrics=R,prefixes=checks)))
if __name__=="__main__":main()
