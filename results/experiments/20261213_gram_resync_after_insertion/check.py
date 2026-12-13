from itertools import product
from collections import Counter
import json
def parse(x,kind):
    mode=par=0
    out=[]
    states=[]
    p=None
    for j,k in enumerate(x):
        c=None
        par ^= (k==1)
        if kind=="cadence":
            if j%4==3:c=4
        elif kind=="fixed":
            if k==p==0:c=0
        else:
            if k==p==2 and kind=="reset":
                c=2
                mode=par=0
            elif k==p==mode:
                c=mode
                mode,par=par,0
        out.append(c)
        states.append((mode,par,k))
        p=k
    return out,states
def main():
    R={}
    for kind in ("cadence","fixed","adaptive","reset"):
        M=Counter()
        for x in product(range(3),repeat=8):
            z=x[:2]+(2,)+x[2:]
            p,P=parse(x,kind);q,Q=parse(z,kind)
            for i in range(9): assert parse(x[:i],kind)==(p[:i],P[:i])
            M["words"]+=1
            g=next((i for i in range(3,8) if x[i-1]==x[i]==2),8)
            M["with_anchor"]+=g<8
            if kind=="reset" and g<8:
                assert p[g]==q[g+1]==2 and P[g]==Q[g+1]
            for i in range(2,8):
                region="no_anchor" if g==8 else "before" if i<g else "after"
                flags=(p[i] is not None, q[i+1] is not None)
                M[region+"_positions"]+=1
                M[region+"_boundary_diff"]+=flags[0]!=flags[1]
                M[region+"_typed_diff"]+=p[i]!=q[i+1]
                M["base_boundaries"]+=flags[0];M["insert_boundaries"]+=flags[1]
            if kind=="reset" and g<8:
                assert p[g:]==q[g+1:]
        R[kind]=dict(M)
    print(json.dumps(R))
if __name__=="__main__":main()
