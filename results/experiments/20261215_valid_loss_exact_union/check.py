import contextlib
import hashlib
import io
import json
from pathlib import Path
import runpy
import sys
import numpy as np
ARMS=("uniform","balanced","ordinal")
def counts(y,b,H):
    valid=(~b)
    k=sum(np.asarray(H[a],dtype=np.int8)*(1<<i) for i,a in enumerate(ARMS))
    bags=np.array([np.bincount(k[valid&(y==c)],minlength=8) for c in (0,1)])
    total=np.array([sum(y==c) for c in (0,1)])
    ok=np.array([sum(b&(y==c)) for c in (0,1)])
    oracle=ok+bags[:,1:].sum(1)
    direct=b.copy()
    for a in ARMS:direct|=H[a]
    assert int(oracle.sum())==int(direct.sum())
    assert np.array_equal(bags.sum(1),total-ok)
    return total,ok,bags
def stats(P):
    n,b,z=P;l=b+z[:,1:].sum(1);score=float(np.mean(l/n))
    def steps(limit,addition):
        rem=float(.6-score if addition else score-.6)
        k=0
        for i in np.argsort(n):
            for _ in range(limit[i]):
                k+=1
                rem-=.5/n[i]
                if (rem<=1e-14 if addition else rem < -1e-14):return k
        return None
    return dict(n=n.tolist(),twin_correct=b.tolist(),repair_masks=z.tolist(),oracle=score,
                union_repairs=int(z[:,1:].sum()),exclusive_repairs=z[:,[1,2,4]].sum(0).tolist(),
                extra_repairs_to_60_if_below=steps(n-l,True) if score<.6 else 0,
                lost_repairs_to_below_60_if_above=steps(z[:,1:].sum(1),False) if score>=.6 else 0)
def main():
    H=dict(uniform=np.array([1,0,0,0],bool),balanced=np.array([0,1,0,0],bool),ordinal=np.array([0,0,1,0],bool))
    y=np.array([0,0,1,1],bool);b=np.zeros(4,bool)
    assert stats(counts(y,b,H))['oracle']==.75
    H['balanced']=H['uniform'];assert stats(counts(y,b,H))['oracle']==.5
    p,q,r,metric,previous=map(lambda s:Path(s).resolve(),sys.argv[1:])
    for f,sha in zip((p,q,r,metric),("6a2d826e236543b7ad75f83a116257cd3582616822899eec058fd3a1aac9b203","b5322d23724fcac9a2133b78f6a9886d5d1c799104fe87a4a07eee8d285e9670","1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520","f35e0e6f9b75759278873401e7bd30838c73f299699174400ed87a5bfe79680f")):
        assert hashlib.sha256(f.read_bytes()).hexdigest()==sha,(f,sha)
    collected={}
    def watch(frame,event,args):
        if event=='line' and frame.f_code.co_name=='main':
            v=frame.f_locals
            if {'yr','scr','H','P','B','yy'}.issubset(v) and len(v['scr'])==4 and set(v['H'])=={'TWIN',*ARMS}:
                k=str(v['yr'])
                if len(v['yy'])==int(v['m'].sum()) and len(v['B'])==len(v['yy']) and all(len(h)==len(v['yy']) for h in v['H'].values()):
                    for a in ('TWIN',*ARMS):
                        assert v['H'][a].dtype==bool
                    collected[k]=counts(v['yy'],v['B'],v['H'])
        return watch if frame.f_code.co_name=='main' else None
    sys.argv=[str(p),str(q),str(r)]
    a=io.StringIO()
    try:
        sys.settrace(watch)
        with contextlib.redirect_stdout(a):
            runpy.run_path(str(p),run_name='__main__')
    finally:
        sys.settrace(None)
    obs=json.loads(a.getvalue())
    expected=json.loads(metric.read_text())
    bounds=json.loads(previous.read_text())
    assert obs['source_pin']==expected['source_pin'] and obs['baseline_pin']==expected['baseline_pin']
    assert set(collected)=={'2020','2021'}
    out={'arms':ARMS,'years':{}}
    for k in collected:
        o,e=obs['results'][k],expected['results'][k]
        assert all(o[i]==e[i] for i in ('n','train','active'))
        for m in o['scores']:
            for name in ('ba','brier','repaired','harmed'):
                assert abs(o['scores'][m][name]-e['scores'][m][name])<1e-10
        s=stats(collected[k])
        n,b,masks=collected[k]
        assert int(n.sum())==e['n']
        assert abs(float(np.mean(b/n))-e['scores']['TWIN']['ba'])<1e-10
        for i,arm in enumerate(ARMS):
            assert int(masks[:,[j for j in range(8) if j&(1<<i)]].sum())==e['scores'][arm]['repaired']
        assert bounds[k]['min']-1e-10 <= s['oracle'] <= bounds[k]['max']+1e-10
        out['years'][k]=s
    ps=list(collected.values())
    out['pooled']=stats(tuple(a+b for a,b in zip(*ps)))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
