from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="b7d3c729dbc3669e53945024874881e6e368daa14a025b662d45f82774d5537a"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='    return dict(common=f,first=np.c_[f,i/24,g],unsigned=np.c_[f,sorted_i/24,k>0,k>1],oldest=np.c_[f,j/24,g])'
assert s.count(needle)==1
s=s.replace(needle,'''    lo=a.min(1);hi=a.max(1);end=a[:,-1];span=hi-lo
    np.testing.assert_equal(g,np.c_[hi-end>.25*span,end-lo>.25*span])
    f=np.c_[f,(end-lo)/np.maximum(span,1e-12),g]
    return dict(common=f,first=np.c_[f,i/24],unsigned=np.c_[f,sorted_i/24],oldest=np.c_[f,j/24])''')
s=s.replace("F['first'][E,-2:].sum(1)","F['common'][E,-2:].sum(1)")
s=s.replace("ci_common=ci(h,M['common']))","ci_common=ci(h,M['common']))")
needle="        out={}"
assert s.count(needle)==1
s=s.replace(needle,'''        good0=M['CUT']|M['common']|M['oldest'];unique=M['first']&~good0
        def ba(a):return float((a[z].mean()+a[~z].mean())/2)
        oracle=dict(base=ba(good0),new=ba(good0|unique),unique=int(sum(unique)),available=int(sum(~good0)))
        out={}''')
s=s.replace("scores=out)","scores=out,oracle=oracle)")
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
