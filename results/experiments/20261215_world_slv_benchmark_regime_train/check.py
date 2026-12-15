from pathlib import Path
import hashlib,sys
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="399e2985fc04b84bc441eec4ff722be4a8cf047cc5def3191309c568b6b5983b"
s=src.read_text()
needle="tt=t[i+1];before=t[i-30]"
assert s.count(needle)==1
s=s.replace(needle,'''B0=np.datetime64('2014-08-15')
keep=(t[i+1]<B0)|(t[i-30]>=B0)
omitted=int(sum(~keep))
i=i[keep]
'''+needle)
a=s.index("        for tag,start");b=s.index("            assert T.sum()",a)
s=s[:a]+'''        train=(i+1)<first-20
        old=np.flatnonzero(train&(tt<B0));new=np.flatnonzero(train&(before>=B0))
        n=min(len(old),len(new));all_idx=np.arange(len(i))
        Tm=dict(old=np.isin(all_idx,old[-n:]),post=np.isin(all_idx,new[-n:]),
                mixed=train,recent=train&(before>=np.datetime64('2015')))
        assert Tm['old'].sum()==Tm['post'].sum()
        for tag,T in Tm.items():
'''+s[b:]
s=s.replace("ci_recent=ci(h,M['recent'][2][k]))","ci_recent=ci(h,M['recent'][2][k]),ci_post=ci(h,M['post'][2][k]))")
s=s.replace("usable_target_origins=len(i),results=R","usable_target_origins=len(i),cross_boundary_omitted=omitted,results=R")
exec(compile(s,str(src),'exec'))
