import itertools as I
from collections import Counter
import json
W=list(I.product((-25,25),repeat=6));N=len(W)
def dtw(a,b,band):
    C=[[999999]*7 for _ in range(7)];C[0][0]=0
    for i in range(1,7):
        for j in range(max(1,i-band),min(6,i+band)+1):
            C[i][j]=abs(a[i-1]-b[j-1])+min(C[i-1][j-1],3+C[i][j-1],3+C[i-1][j])
    return C[6][6]
def edit(a,b):
    C=[[0]*7 for _ in range(7)]
    for i in range(7):C[i][0]=C[0][i]=27*i
    for i in range(1,7):
        for j in range(1,7):
            C[i][j]=min(C[i-1][j-1]+abs(a[i-1]-b[j-1]),27+C[i][j-1],27+C[i-1][j])
    return C[6][6]
def word(i):return ''.join('+' if x>0 else '-' for x in W[i])
out={}
for name,dist in {'L1':lambda a,b:sum(abs(x-y) for x,y in zip(a,b)),
                  'dtw_band1':lambda a,b:dtw(a,b,1),'dtw_unbounded':lambda a,b:dtw(a,b,6),'edit':edit}.items():
    D=[[dist(a,b) for b in W] for a in W]
    for i,j in I.product(range(N),repeat=2):
        assert D[i][j]==D[j][i] and (D[i][j]==0)==(i==j)
        assert D[i][j]==dist(W[i][::-1],W[j][::-1])
    tri=bad=0;worst=0;ex=None;ties=Counter()
    for i in range(N):
        m=min(D[i][j] for j in range(N) if i!=j)
        ties[sum(D[i][j]==m for j in range(N) if i!=j)]+=1
        for j,k in I.combinations([u for u in range(N) if u!=i],2):
            tri+=1;v=D[j][k]-D[j][i]-D[i][k]
            if v>0:bad+=1
            if v>worst:
                worst=v;ex=dict(a=word(j),via=word(i),b=word(k),direct=D[j][k],via_left=D[j][i],via_right=D[i][k])
    out[name]=dict(words=N,triangles=tri,violations=bad,max_excess_units=worst,witness=ex,nearest_ties=ties)
assert out['L1']['violations']==out['edit']['violations']==0
print(json.dumps(out,indent=2))
