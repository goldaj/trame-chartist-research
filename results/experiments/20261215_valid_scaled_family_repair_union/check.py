from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
OFF=("uniform","balanced","ordinal")
S=("common_scaled","fixed_scaled","inverse_scaled","crossing_scaled")
PINS=["6a2d826e236543b7ad75f83a116257cd3582616822899eec058fd3a1aac9b203","b5322d23724fcac9a2133b78f6a9886d5d1c799104fe87a4a07eee8d285e9670","1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520","f35e0e6f9b75759278873401e7bd30838c73f299699174400ed87a5bfe79680f","45b0633f958ec3a4c1d23c95fc5a8a39ff23dffb74ff6f1db3f8260032fccc42","ae26294e0fdf77060ce5d8749cc3d2b8660cbb7f256562b9569557bb920bef0d"]
def replay(script,args,ref,narms,arms):
    collected={}
    def watch(frame,event,args):
        if event=='line' and frame.f_code.co_name=='main':
            v=frame.f_locals
            if {'yr','scr','H','P','B','yy','m','t'}.issubset(v) and len(v['scr'])==narms and all(a in v['H'] for a in ('TWIN',*arms)):
                if len(v['yy'])==int(v['m'].sum()) and len(v['B'])==len(v['yy']) and all(len(h)==len(v['yy']) for h in v['H'].values()):
                    collected[str(v['yr'])]=(v['t'][v['m']].copy(),v['yy'].copy(),{a:v['H'][a].copy() for a in ('TWIN',*arms)})
        return watch if frame.f_code.co_name=='main' else None
    sys.argv=[str(script),*map(str,args)]
    a=io.StringIO()
    try:
        sys.settrace(watch)
        with contextlib.redirect_stdout(a):
            runpy.run_path(str(script),run_name='__main__')
    finally:
        sys.settrace(None)
    obs=json.loads(a.getvalue())
    expected=json.loads(ref.read_text())
    assert obs['source_pin']==expected['source_pin'] and obs['baseline_pin']==expected['baseline_pin']
    assert set(collected)=={'2020','2021'}
    for k,(t,y,H) in collected.items():
        o,e=obs['results'][k],expected['results'][k]
        assert len(t)==e['n'] and all(o[i]==e[i] for i in ('n','train','active'))
        for m in o['scores']:
            for name in ('ba','brier','repaired','harmed'):
                assert abs(o['scores'][m][name]-e['scores'][m][name])<1e-10
        b=H['TWIN']
        assert abs(.5*(b[y].mean()+b[~y].mean())-e['scores']['TWIN']['ba'])<1e-10
        for arm in arms:
            assert int(sum(H[arm]&~b))==e['scores'][arm]['repaired']
            assert int(sum(~H[arm]&b))==e['scores'][arm]['harmed']
    return collected
def summarize(y,A):
    b=A['TWIN']; n=np.array([sum(~y),sum(y)])
    menus={'loss':OFF,'core':OFF+S[:1],'controls':OFF+S[:3],'all':OFF+S,
           'with_midday':OFF+(S[0],S[1]),'with_inverse':OFF+(S[0],S[2]),'with_natural':OFF+(S[0],S[3])}
    def join(a):return np.logical_or.reduce([b,*[A[k] for k in a]])
    pred={k:join(a) for k,a in menus.items()}
    for a,c in zip(['loss','core','controls'],['core','controls','all']):
        assert not np.any(pred[a]&~pred[c])
    def counts(p):return np.array([sum(p&~y),sum(p&y)])
    base=counts(b)
    rows={k:dict(ba=float(np.mean(counts(p)/n)),repairs=(counts(p)-base).tolist()) for k,p in pred.items()}
    return dict(n=n.tolist(),baseline_correct=base.tolist(),menus=rows,novel_natural=(counts(pred['all'])-counts(pred['controls'])).tolist())
def main():
    off,amp,phase,ref,scale,sref=paths=[Path(p).resolve() for p in sys.argv[1:]]
    for p,h in zip(paths,PINS):assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    a=replay(off,[amp,phase],ref,4,OFF)
    b=replay(scale,[],sref,9,S)
    out={};ys=[];data={}
    for k,(t,y,e) in a.items():
        tt,yy,f=b[k];np.testing.assert_array_equal(t,tt);np.testing.assert_array_equal(y,yy)
        np.testing.assert_array_equal(e['TWIN'],f['TWIN'])
        o=e|f;out[k]=summarize(y,o)
        for arm,v in o.items():data.setdefault(arm,[]).append(v)
        ys.append(y)
    out['pooled']=summarize(np.concatenate(ys),{a:np.concatenate(v) for a,v in data.items()})
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
