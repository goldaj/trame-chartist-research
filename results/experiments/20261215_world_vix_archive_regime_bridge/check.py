from pathlib import Path
import sys,hashlib,csv,json
from decimal import Decimal
PINS=('c7d02fdaf32fb73b2cbab2c8e2cb21149cad49683d990fb1843f45091a3f8e91',
      '89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679')
def read(p):
    C={}
    with p.open() as f:
        for x in csv.DictReader(f):
            d=x['date'];assert d<'2022-01-01' and (not C or d>next(reversed(C)))
            z=Decimal(x['close']);assert z>0 and z.quantize(Decimal('0.01'))==z
            C[d]=z
    return C
def main():
    p,q=map(Path,sys.argv[1:3])
    assert tuple(hashlib.sha256(i.read_bytes()).hexdigest() for i in [p,q])==PINS
    A,B=[read(i) for i in (p,q)]
    D=sorted(A.keys()&B.keys());l,h=D[0],D[-1]
    dates={k:{d for d in v if l<=d<=h} for k,v in [('archive',A),('fred',B)]}
    da={j:i for i,j in enumerate(A)};db={j:i for i,j in enumerate(B)}
    ok=[(d,e) for d,e in zip(D,D[1:]) if da[e]==da[d]+1 and db[e]==db[d]+1]
    sgn=lambda x:int(x>0)-int(x<0)
    print(json.dumps(dict(pins=PINS,n_archive=len(A),first_archive=min(A),last_archive=max(A),n_fred=len(B),
        dates_overlap=len(D),first_overlap=l,last_overlap=h,close_exact=sum(A[d]==B[d] for d in D),
        max_close_diff_cents=int(100*max(abs(A[d]-B[d]) for d in D)),
        missing_fred=len(dates['archive']-dates['fred']),missing_mirror=len(dates['fred']-dates['archive']),
        adjacent_common=len(ok),sign_agreed=sum(sgn(A[e]-A[d])==sgn(B[e]-B[d]) for d,e in ok),
        archive_pre_20141006=sum(d<'2014-10-06' for d in A),archive_post_20141006=sum(d>='2014-10-06' for d in A),
        unique_pre_fred=sum(d<min(B) for d in A)),indent=2))
if __name__=="__main__":main()
