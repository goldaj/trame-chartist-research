from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="66387431714a12d0c316c46fea8135d732ee587e30bee3ddb4af3aae25b19df4"
s=src.read_text().replace('D={}\nfor yr','D={};bank=[]\nfor yr')
s=s.replace('    D[yr]=dict(','''    u=n==1;f=(P0['quorum2']>p)==y
    assert np.all(f[u]==H[u])
    low=f&~u;high=f|u
    assert np.all(low<=f) and np.all(f<=high)
    def count(z):return [int(sum(z&y)),int(sum(z&~y))]
    den=count(np.ones(len(y),bool))
    formula=dict(den=den,uncertain=count(u),benefit=count(u&~f),harm=count(u&f),
                 lower=ba(low),base=ba(f),upper=ba(high))
    counts=np.array([den,count(low),count(f),count(high)])
    bank.append(counts)
    D[yr]=dict(bound=formula,''')
tail="""T=sum(bank)
pool={k:float(np.mean(v/T[0])) for k,v in zip(('lower','base','upper'),T[1:])}
print(json.dumps(dict(pins=pins,data=D,pooled=pool),indent=2))"""
s=s.replace("print(json.dumps(dict(pins=pins,data=D),indent=2))",tail)
exec(compile(s,str(src),'exec'))

