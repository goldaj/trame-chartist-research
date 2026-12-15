from pathlib import Path
import sys,hashlib,io,contextlib,json
f=Path(sys.argv[1]);s=f.read_bytes();pin="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
assert hashlib.sha256(s).hexdigest()==pin
s=s.decode();i=s.index("def glyph");j=s.index("\ndef past",i)
s=s[:i]+'''def glyph(a):
    op,hi,lo,cl,v=np.moveaxis(a,-1,0)
    core=np.log(np.column_stack((hi.max(1),lo.min(1),cl[:,-1]))/op[:,:1])
    x=np.log(cl/op);mag=np.abs(x)
    w=np.divide(v,v.sum(1,keepdims=True),out=np.full_like(v,1/24),where=v.sum(1,keepdims=True)>0)
    b=np.c_[core,np.sort(w,axis=1)[:,-6:].sum(1),mag.sum(1),mag.max(1),np.mean(x>0,axis=1)]
    def fields(W):
        pos=np.sum(W*(x>0),axis=1)-np.mean(x>0,axis=1)
        high=np.sum(W*mag,axis=1)-mag.mean(1)
        centroid=np.sum(W*(x>0)*np.linspace(-.5,.5,24),axis=1)
        return np.c_[b,pos,high,centroid]
    return [core,b,fields(w),fields(np.roll(w,12,axis=1))]
'''+s[j:]
q='    assert np.any(glyph(P)[1]!=glyph(Q)[1])'
assert q in s
s=s.replace(q,'''    np.testing.assert_equal(glyph(P)[1],glyph(Q)[1])
    P[0,:,4]=1;P[0,0,4]=20;P[0,0,3]=101;P[0,12,3]=99
    np.testing.assert_equal(glyph(P)[0],glyph(P)[3][:,:3])
    assert np.any(glyph(P)[2][:,-3:]!=glyph(P)[3][:,-3:])
    P2=P.copy();P2[:,:,4]*=10
    for x,y in zip(glyph(P),glyph(P2)):np.testing.assert_allclose(x,y,rtol=0,atol=1e-14)''')
s=s.replace('"dates","halves","rotated"','"margins","ordered","volume_rotated"')
z={"__name__":"__main__"}; buf=io.StringIO()
with contextlib.redirect_stdout(buf):exec(compile(s,str(f),"exec"),z)
out=json.loads(buf.getvalue());out["replay_sha"]=pin
print(json.dumps(out,indent=2))
