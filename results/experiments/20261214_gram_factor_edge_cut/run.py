from itertools import product
import json
E=list(product(range(3),range(3,6)))
G=(-1,1,-1,1,-1,1)
ST=list(product((-1,1),repeat=6))
CUT=[tuple(bool(m>>i&1) for i in range(6)) for m in range(64)]
def path_count(edges,i,j):
    graph=[set() for _ in range(6)]
    for a,b in edges:
        graph[a].add(b)
        graph[b].add(a)
    def visit(a,seen):
        if a==j: return 1
        return sum(visit(b,seen|{b}) for b in graph[a]-seen)
    return visit(i,{i})
def run():
    cert=[0]*3
    false=[0]*3
    total=0
    for use in product((False,True),repeat=9):
        es=[e for e,u in zip(E,use) if u]
        unused=[e for e,u in zip(E,use) if not u]
        dist=[sum(v[a]*v[b]!=G[a]*G[b] for a,b in es) for v in ST]
        for i,j in unused:
            d=min(cost for v,cost in zip(ST,dist) if v[i]*v[j]!=G[i]*G[j])
            cut=min(sum(flags[a]!=flags[b] for a,b in es) for flags in CUT if flags[i]!=flags[j])
            assert d==cut
            n=path_count(es,i,j)
            total+=1
            for k in range(3):
                cert[k]+=d>k
                false[k]+=n>k>=d
    es=[(0,3),(1,3),(1,4),(1,5),(2,4),(2,5)]
    i,j=0,4
    n=path_count(es,i,j)
    c=min(sum(f[a]!=f[b] for a,b in es) for f in CUT if f[i]!=f[j])
    assert n==2 and c==1
    return dict(graphs=512,unseen_pairs=total,certificates=cert,false_path_count_certificates=false,fixture=dict(paths=n,mincut=c))
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
