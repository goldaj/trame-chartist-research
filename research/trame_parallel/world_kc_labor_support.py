"""WORLD: geometric support of release states, no trading inputs or label."""
from collections import Counter
import json
from research.trame_parallel.world_kc_labor_full_clock import load
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hull(points):
    v=sorted(set(points))
    def half(items):
        h=[]
        for u in items:
            while len(h)>1 and cross(h[-2],h[-1],u)<=0:h.pop()
            h.append(u)
        return h[:-1]
    return half(v)+half(v[::-1])
def inside(poly,p):return all(cross(x,y,p)>=-1e-12 for x,y in zip(poly,poly[1:]+poly[:1]))
def main():
    v,_=load();a=[(x[3],x[4]) for x in v if x[0].year<=2016];b=[x for x in v if x[0].year>=2017]
    assert len(a)==29 and len(b)==60
    bounds=[(min(c),max(c)) for c in zip(*a)];p=hull(a)
    assert len(p)>=3 and all(inside(p,x) for x in a)
    signs=set(tuple(i>0 for i in x) for x in a);cnt={}
    for x in b:
        d=cnt.setdefault(x[0].year,Counter({"n":0,"outside_box":0,"outside_hull":0,"new_sign_pair":0,"outside_level":0,"outside_momentum":0}))
        s=x[3:];z=[not l<=j<=h for j,(l,h) in zip(s,bounds)]
        d["n"]+=1;d["outside_box"]+=any(z);d["outside_hull"]+=not inside(p,s)
        d["new_sign_pair"]+=tuple(j>0 for j in s) not in signs
        d["outside_level"]+=z[0];d["outside_momentum"]+=z[1]
    print(json.dumps(dict(bounds=bounds,hull_vertices=len(p),train=len(a),new_editions=len(b),by_year=cnt),indent=2,sort_keys=True))
if __name__=="__main__":main()
