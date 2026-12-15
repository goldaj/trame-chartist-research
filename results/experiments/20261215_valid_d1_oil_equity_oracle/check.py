import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='eaac360715382dc18366546179cac9216178c14815fa420b056bf493f09f2e3c'
args=sys.argv.copy()
exec(compile(raw.decode().split('\nO={}',1)[0],str(src),'exec'))
M=load(args[8],'3c1abe0d06c20e99701cfa7a986308832929d4274858971784ca98e6bb51ca45',[args[0],args[9],args[10],args[11],args[2]],lambda s:s.replace("exec(compile(s,str(src),'exec'))","exec(compile(s.split(\"O={'train'\",1)[0],str(src),'exec'))"))
for k in ('t','o','y','p','base'):np.testing.assert_equal(M[k],V[k])
O={}
for yr,ref in [(2020,.8056236216613579),(2021,.7500604083605169)]:
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    K=np.unique(np.stack([v[m]>p for v in V['arms'].values()]+[F['arms'][k][m]>p for k in ('returns','prefix','confirmation')]),axis=0)
    old=(K==y).any(0);assert np.isclose(w@old,ref)
    A={k:(v[m]>p)==y for k,v in M['A'].items()}
    ctrl=old|A['returns']|A['matched']|A['lag']
    new=A['word']&~ctrl
    O[yr]=dict(n=int(sum(m)),qualified=int(sum(m&M['ok'])),distinct=len(K),old_oracle=float(w@old),
        oracle_with_controls=float(w@ctrl),oracle_all=float(w@(ctrl|new)),unique_word_after_controls=int(sum(new)),unique_word_by_class=[int(sum(new&~y)),int(sum(new&y))],
        new_vs_menu={k:int(sum(v&~old)) for k,v in A.items()},ba={k:float(w@v) for k,v in A.items()})
print(json.dumps(O,indent=2))
