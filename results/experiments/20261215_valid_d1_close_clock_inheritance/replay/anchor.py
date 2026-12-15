from pathlib import Path
import sys,hashlib,io,contextlib,json
f=Path(sys.argv[1]);s=f.read_bytes()
pin="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
assert hashlib.sha256(s).hexdigest()==pin
s=s.decode()
i=s.index("def glyph");j=s.index("\ndef past",i)
s=s[:i]+'''def glyph(a):
    op,hi,lo,cl,_=np.moveaxis(a,-1,0)
    core=np.log(np.column_stack((hi.max(1),lo.min(1),cl[:,-1]))/op[:,:1])
    W=np.log(cl/op[:,:1])
    shift=W[:,:12].mean(1)
    def parse(w,shift,mobile):
        e=None
        r=[]
        for i,p in enumerate(w):
            a=shift if i>=12 else 0
            if e is None:
                if abs(p-a)>.0005:e=(i,a,p>a)
            else:
                j,u,side=e
                ref=a if mobile else u
                if abs(p-ref)<=.0001:
                    assert j<i
                    r.append((i,side,abs(p-u)>.0001))
                    e=None
        return r
    p=np.zeros(24);p[0]=-.001;p[1:12]=-.0004;p[12]=p[:12].mean()
    assert parse(p,p[:12].mean(),True)[0]==(12,False,True)
    assert parse(p,p[:12].mean(),False)[0]==(13,False,False)
    def pack(z):
        return np.array([[len(r),sum(side for i,side,d in r),sum(i>=12 for i,side,d in r)] for r in z])/24
    F=[parse(w,v,False) for w,v in zip(W,shift)]
    L=[parse(w,v,True) for w,v in zip(W,shift)]
    globals()['audit']=dict(fixed=sum(map(len,F)),live=sum(map(len,L)),
        live_needs_new_anchor=int(sum(d for r in L for i,side,d in r)),
        word_diff=int(np.any(pack(F)!=pack(L),axis=1).sum()))
    return [core,np.c_[core,pack(F)],np.c_[core,pack(L)],np.c_[core,shift,abs(shift),np.zeros(len(shift))]]
'''+s[j:]
s=s.replace("    assert np.any(glyph(P)[1]!=glyph(Q)[1])","    np.testing.assert_equal(glyph(P)[1],glyph(Q)[1])")
s=s.replace('"dates","halves","rotated"','"anchor_frozen","anchor_updated","shift_only"')
z={"__name__":"__main__"}; buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(s,str(f),"exec"),z)
out=json.loads(buf.getvalue());out["audit"]=z["audit"];out["replay_sha"]=pin
print(json.dumps(out,indent=2))
