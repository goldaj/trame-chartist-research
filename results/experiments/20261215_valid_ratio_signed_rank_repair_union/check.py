from pathlib import Path
import contextlib,hashlib,io,json,linecache,runpy,sys
import numpy as np
E=("ratio_handoff_scaled","ratio_early_scaled","btc_scaled")
PINS=["0bbe42e559813866395675b62ab1e6842e190f5570df5ce861cae76545dd2103","9632c5f1013e5fb044fb6e163b453b8045a97cf830131fda1cd12146101be079","f933e14716f27d48aaf1760969d4cb4e493df8ef1b261c8f5d98c72357cab90f","b8ad6d2c102f4ee782660f2044517874aec1a7555e8066643404e2c042c5d469"]
def replay(script,ref,arms):
    collected={}
    def watch(frame,event,args):
        if event=='line' and frame.f_code.co_name=='main' and linecache.getline(str(script),frame.f_lineno).lstrip().startswith("R[str(yr)]="):
            v=frame.f_locals
            assert len(v['yy'])==int(v['m'].sum())
            collected[str(v['yr'])]=(v['t'][v['m']].copy(),v['yy'].copy(),{a:v['H'][a].copy() for a in ('TWIN',*arms)})
        return watch if frame.f_code.co_name=='main' else None
    sys.argv=[str(script)]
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
    assert set(collected)==set(expected['results'])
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
    menus={'signed':('five_signed',),**{k:('five_signed',k) for k in E},'all':('five_signed',*E)}
    def join(a):return np.logical_or.reduce([b,*[A[k] for k in a]])
    def counts(p):return np.array([sum(p&~y),sum(p&y)])
    base=counts(b);s0=counts(join(menus['signed']))
    out={}
    for k,a in menus.items():
        p=join(a); win=counts(p); ba=float(np.mean(win/n))
        slack=ba-.6
        out[k]=dict(ba=ba,repairs=(win-base).tolist(),extra=(win-s0).tolist(),
             max_if_cheapest=int(np.floor(slack*2*max(n))) if slack>=0 else None,
             max_guaranteed=int(np.floor(slack*2*min(n))) if slack>=0 else None)
    all_votes=join(menus['all'])
    return dict(n=n.tolist(),twin_correct=base.tolist(),menus=out,
                ratio_unique_over_equal_controls=counts(all_votes&~join(('five_signed',*E[1:]))).tolist())
def main():
    s,sref,r,rref=paths=[Path(p).resolve() for p in sys.argv[1:]]
    for p,h in zip(paths,PINS):assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    a=replay(s,sref,('five_signed',))
    b=replay(r,rref,E)
    out={};ys=[];data={}
    for k,(tt,yy,f) in sorted(b.items()):
        t,y,e=a[k[:4]]; j=np.searchsorted(t,tt)
        np.testing.assert_array_equal(t[j],tt);np.testing.assert_array_equal(y[j],yy)
        v={k:h[j] for k,h in e.items()}
        np.testing.assert_array_equal(v['TWIN'],f['TWIN'])
        o=v|f;out[k]=summarize(yy,o)
        for arm,u in o.items():data.setdefault(arm,[]).append(u)
        ys.append(yy)
    out['pooled']=summarize(np.concatenate(ys),{a:np.concatenate(v) for a,v in data.items()})
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
