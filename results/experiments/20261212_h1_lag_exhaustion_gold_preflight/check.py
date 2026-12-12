from packet_input import assets,read,FIRST,END,H,sha256,Path,np,Counter,json
from parent import online
import sys

def result(a,b,m=False):
    return dict(online(a,b,m))
def spacing(q,valid):
    pos=[k for k in q]
    run=np.cumsum(~np.array(valid))
    return float(np.mean([b-a for a,b in zip(pos,pos[1:]) if run[a]==run[b]]))
if __name__=="__main__":
    t,x=read('H1',Path('input'),H)
    k=np.searchsorted(t,END);t,x=t[:k],x[:k]
    pin=sha256(t.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    B={int(tm):int(close>op) for tm,op,close in zip(t,x[:,0],x[:,3]) if FIRST<=tm<END}
    G,pins=assets(Path(sys.argv[1]),'PAXGUSDT')
    G={tm:int(close>op) for tm,(op,close,_) in G.items() if np.isfinite((op,close)).all() and min(op,close)>0}
    assert len(pins)==12
    grid=list(range(FIRST,END,H))
    packet=[]
    for tm in grid:
        s=tm-H
        packet.append((B.get(s),G.get(s),G.get(s-24*H)))
    v=[None not in p for p in packet]
    a,b,d=zip(*((p if ok else (None,None,None)) for p,ok in zip(packet,v)))
    cases={};ref=result(a,b)
    for name,x,y,m in [('fixed',a,b,False),('moving',a,b,True),('swap',b,a,False),('one_day_lag',a,d,False)]:
        out=result(x,y,m)
        k=len(x)//2
        assert result(x[:k],y[:k],m)=={i:s for i,s in out.items() if i<k}
        assert all(v[i] for i in out)
        common=out.keys()&ref.keys()
        cases[name]=dict(n=len(out),intersection=len(common),jaccard=len(common)/len(out.keys()|ref.keys()),spacing=spacing(out,v),
            first_expiry=Counter(map(str,out.values())))
    assert list(online([0,1,None,1,0,1],[0,0,0,0,0,0]))==[]
    print(json.dumps(dict(grid=len(grid),support=sum(v),cases=cases,source=pin,paxg_pins=pins),sort_keys=True))
