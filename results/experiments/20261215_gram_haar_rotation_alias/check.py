from fractions import Fraction
import itertools,json
N=24
def haar():
    H=[[1]*N]
    for v in (1,2,4):
        width=N//v;half=width//2
        for j in range(v):
            H.append([1 if j*width<=i<j*width+half else -1 if j*width+half<=i<(j+1)*width else 0 for i in range(N)])
    return H
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def rank(A):
    A=[list(map(Fraction,a)) for a in A];k=0
    for j in range(N):
        p=next((x for x in range(k,len(A)) if A[x][j]),None)
        if p is None:continue
        A[k],A[p]=A[p],A[k];d=A[k][j]
        A[k]=[x/d for x in A[k]]
        for x in range(len(A)):
            if x!=k:
                d=A[x][j];A[x]=[u-d*v for u,v in zip(A[x],A[k])]
        k+=1
        if k==len(A):return k
    return k
def main():
    H=haar();k0=rank(H);assert k0==8
    G=[dot(a,a) for a in H]
    assert all(dot(a,b)==0 for j,a in enumerate(H) for b in H[j+1:])
    R={}
    for shift in range(N):
        F=[a[shift:]+a[:shift] for a in H]
        k=rank(H+F);entry={'joint_rank':k,'common_dim':16-k}
        if k==8:
            V=[[Fraction(dot(a,b),g) for b,g in zip(H,G)] for a in F]
            for a,v in zip(F,V):
                assert a==[sum(v[j]*H[j][i] for j in range(k0)) for i in range(N)]
            # Orthogonality in the normalized coordinates follows if V G V^T = G.
            for i,j in itertools.product(range(k0),repeat=2):
                assert sum(V[i][r]*G[r]*V[j][r] for r in range(k0))==(G[i] if i==j else 0)
            entry['reexpressed']=True
        R[shift]=entry
    assert [k for k,r in R.items() if r.get('reexpressed')]==list(range(0,24,3))
    assert {r['joint_rank'] for j,r in R.items() if j%3!=0}=={15}
    x=[0]*N;x[1]=1;x[2]=-1;y=[-z for z in x]
    assert [dot(a,x) for a in H]==[dot(a,y) for a in H]
    F=[a[1:]+a[:1] for a in H]
    assert [dot(a,x) for a in F]!=[dot(a,y) for a in F]
    print(json.dumps(dict(rotations=R,histogram_colliding_paths=[x,y],equal_absolute_budget=sum(map(abs,x))),indent=2))
if __name__=="__main__":main()
