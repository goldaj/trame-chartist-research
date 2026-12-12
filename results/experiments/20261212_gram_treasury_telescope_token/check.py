from itertools import product
def s(x):return (x>0)-(x<0)
def robust(x,b):return s(x) if abs(x)>b else 0
def token(a,b,c,edge):
    return s(b-a),s(c-b),robust(c-a,edge)
def emit(rows,cut,edge):
    seen=[r for r in rows if r[0]<=cut]
    out={}
    for x,y,z in zip(seen,seen[1:],seen[2:]):
        if not (y[1]==x[1]+1 and z[1]==y[1]+1 and x[2]==y[2]==z[2]):continue
        out[z[1]]=token(x[3],y[3],z[3],edge)
    return out
def main():
    naïve=new=opposite_extra=0
    for a,b,c in product(range(-4,5),repeat=3):
        q=token(a,b,c,2);w=token(a,b,c,4)
        new+=bool(q[-1]);naïve+=bool(w[-1])
        opposite_extra+=bool(q[-1] and not w[-1] and q[0]*q[1]==-1)
        for x,y,z in product((-1,1),repeat=3):
            assert (b+y-a-x)+(c+z-b-y)==c-a+z-x
            assert not q[-1] or q[-1]==s(c-a+z-x)
    assert token(0,4,3,2)==(1,-1,1) and token(0,4,3,4)==(1,-1,0)
    assert token(0,4,2,2)==(1,-1,0)
    rows=[(10,1,'HS',0),(20,2,'HS',4),(30,3,'HS',3),(40,4,'HS',1)]
    assert emit(rows,29,2)=={}
    assert emit(rows,30,2)==emit(rows[:-1]+[(40,4,'MC',500)],30,2)=={3:(1,-1,1)}
    assert emit(rows[:2]+[(30,3,'MC',3)],30,2)=={}
    assert emit([rows[0],rows[2],rows[3]],40,2)=={}
    print('729 fixtures: confident naive',naïve,'telescoped',new,'extra',new-naïve,
          'extra with opposed local signs',opposite_extra)
if __name__=='__main__':main()
