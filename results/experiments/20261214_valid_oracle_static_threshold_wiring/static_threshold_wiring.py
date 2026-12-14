import ast
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

HELPERS = {
    "research/token_grammar/triscope.py": "d3d95bf5e2c9fea0328bd862c93ca29778ad484217c8c12d0b4f849a7e276432",
    "research/token_grammar/wickchoir.py": "8e8c6248b8a5bdf2d4c752ddd9668df5b1c7e5997ea3842c0ea27c41da85a13f",
    "research/s3r_exotic/dr8.py": "ef7ed4a34766e60625df8685a3819631f4155dac47455603f775584fdccae74b",
}
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def analyze(s):
    m=ast.parse(s)
    n=list(ast.walk(m))
    imports=[(x.module, a) for x in m.body if isinstance(x,ast.ImportFrom)
             for a in x.names if (a.asname or a.name)=="summary"]
    if len(imports)!=1 or imports[0][0] not in (
        "research.token_grammar.wickchoir","research.token_grammar.triscope"
    ) or imports[0][1].name!="summary":
        return "helper"
    if any((isinstance(x,(ast.FunctionDef,ast.ClassDef)) and x.name=="summary") or
           (isinstance(x,ast.Name) and x.id=="summary" and isinstance(x.ctx,(ast.Store,ast.Del))) or
           (isinstance(x,ast.arg) and x.arg=="summary") or
           (isinstance(x,ast.alias) and (x.asname or x.name) in ("summary","*") and x is not imports[0][1])
           for x in n):
        return "shadow"
    saves=[x for x in n if isinstance(x,ast.Call) and ast.unparse(x.func)=="np.savez_compressed"]
    if len(saves)!=1:
        return "export_count"
    save=saves[0]
    keys={k.arg:k.value for k in save.keywords}
    if set(keys)!={"t","y","prior","adjustable",None} or len(keys)!=len(save.keywords):
        return "schema"
    args=[keys[k] for k in ("t","y","prior",None)]
    if not all(isinstance(z,ast.Name) for z in args):return "export_binding"
    target=[z.id for z in args]
    for f in (z for z in m.body if isinstance(z,ast.FunctionDef)):
        for i,x in enumerate(f.body):
            if not isinstance(x,ast.Expr) or x.value is not save:continue
            for j in range(i-1,-1,-1):
                y=f.body[j]
                if not isinstance(y,ast.Assign) or not isinstance(y.value,ast.Call):continue
                if ast.unparse(y.value.func)!="dict":continue
                pp=[k.value for k in y.value.keywords if k.arg=="pooled"]
                if len(pp)!=1 or not isinstance(pp[0],ast.Call) or ast.unparse(pp[0].func)!="summary":return "pool"
                pool=pp[0]
                if pool.keywords or not all(isinstance(z,ast.Name) for z in pool.args) or [z.id for z in pool.args]!=target:
                    return "binding"
                for gap in f.body[j+1:i]:
                    if not isinstance(gap,ast.Expr) or not isinstance(gap.value,ast.Call):
                        return "gap"
                    # Only inert output housekeeping from the verified scripts.
                    line=ast.unparse(gap.value)
                    fnames=["out.mkdir(","(out / 'metrics.json').write_text(json.dumps("]
                    if not any(line.startswith(pr) for pr in fnames) or any(
                        isinstance(z,ast.NamedExpr) or
                        (isinstance(z,ast.Call) and ast.unparse(z.func) not in
                         {"out.mkdir","(out / 'metrics.json').write_text","json.dumps"})
                        for z in ast.walk(gap.value)):
                        return "gap"
                return "prior"
    return "scope"

FIXTURE = """from research.token_grammar.wickchoir import summary
def run():
    result=dict(pooled=summary(t,y,p,P))
    out.mkdir(parents=True,exist_ok=True)
    (out / 'metrics.json').write_text(json.dumps(result)+'\\n')
    np.savez_compressed(out/'private_predictions.npz',t=t,y=y,prior=p,adjustable=adj,**P)
"""
def run(root, links, schema, manual):
    assert all(sha(root/p)==h for p,h in HELPERS.items())
    assert analyze(FIXTURE)=="prior"
    assert analyze(FIXTURE.replace("prior=p","prior=q"))=="binding"
    assert analyze(FIXTURE.replace("def run():","def run(summary):"))=="shadow"
    assert analyze(FIXTURE.replace("    out.mkdir","    p=q\n    out.mkdir"))=="gap"
    assert analyze(FIXTURE.replace("prior=p","prior=p,prior_alt=p"))=="schema"
    result={}
    for h in ("H","D"):
        single=set(next(x["ids"] for x in schema[h]["signatures"] if x["fields"]==["prior"]))
        statuses=Counter()
        good={}
        for q in links[h]["matched"]:
            i=str(q["id"])
            p=root/"research/token_grammar"/q["scripts"][0]
            assert len(q["scripts"])==1 and sha(p)==q["implementation_sha256"]
            k=analyze(p.read_text()) if q["id"] in single else "archive_auxiliary_threshold"
            statuses[k]+=1
            if k=="prior":
                assert i not in manual[h] or manual[h][i]["key"]=="prior"
                good[i]={"key":"prior","source":p.relative_to(root).as_posix(),"implementation_sha256":sha(p)}
        result[h]={"counts":dict(statuses),"manual_agreements":len(set(good)&set(manual[h])),
                   "new":len(set(good)-set(manual[h])),"mapping":good}
    return result

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),*(json.loads(Path(x).read_bytes()) for x in sys.argv[2:])),indent=2))
