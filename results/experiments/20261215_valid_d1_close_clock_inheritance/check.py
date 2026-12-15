from pathlib import Path
import contextlib,hashlib,io,json,sys,tempfile
base={
'extrema':'273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9',
'wick':'c5a76e4ad044ca2d1c4830241f0786acd761075227349ab2325e1d445d2ca4ab',
'anchor':'3cdfe1f2af60d0e69e7484c6f9997e0e8eaf1e428df59dca134ef45ab07e3d66',
'volume':'36d792b961abd480215e9a11e0b5fbb81efcd51e535fde1891caf010ca073283'}
def read(name,src):
    s=Path(src).read_bytes();assert hashlib.sha256(s).hexdigest()==base[name]
    return s.decode()
def amend(s):
    assert s.count("np.arange(24,0,-1)")==1 and s.count("w[i]*=7")==1
    return s.replace("np.arange(24,0,-1)","np.arange(23,-1,-1)").replace("w[i]*=7","assert ht[i+1]==test+tr.H1;w[i+1]*=7")
def execute(s,path,args=()):
    saved=sys.argv[:];out=io.StringIO()
    try:
        sys.argv=[str(path),*(str(x) for x in args)]
        with contextlib.redirect_stdout(out):exec(compile(s,str(path),"exec"),{"__name__":"__main__"})
    finally:sys.argv=saved
    return json.loads(out.getvalue())
def main():
    old={x:Path(y) for x,y in zip(base,sys.argv[1:])}; assert len(old)==4
    src={x:read(x,y) for x,y in old.items()};result={}
    with tempfile.TemporaryDirectory() as d:
        patched={x:amend(src[x]) for x in ("extrema","wick")}
        p=Path(d)/"extrema.py";p.write_text(patched["extrema"])
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        for x,s in src.items():
            direct=x in patched
            a=execute(s,old[x],() if direct else [old["extrema"]])
            b=execute(patched[x] if direct else s.replace(base["extrema"],h),old[x],() if direct else [p])
            assert a["n"]==b["n"]==1826 and a["eligible"]==b["eligible"] and a["adjusted"]==b["adjusted"]
            assert a["scores"][0]==b["scores"][0]
            result[x]=dict(adjusted=b["adjusted"],scores_original=a["scores"],scores_utc=b["scores"],orig_audit=a.get("audit"),utc_audit=b.get("audit"))
    print(json.dumps(dict(inputs=base,results=result),indent=2))
if __name__=="__main__":main()
