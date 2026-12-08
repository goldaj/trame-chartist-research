"""D1-507: July 2021 compact CES against the three archived Table B-1 rows."""
from hashlib import sha256
import json
from pathlib import Path
P="6f9070d2a990dcf55f2bb87eb267f1d598651b19"
BASE="https://www.bls.gov/news.release/archives/"
DATES=("08062021","09032021","10082021")
LINES=(1660,1635,1626)
def paths(x):
    a,b,c=x
    # In October the first current-year column is July. June comes from September only in the conditional contrast.
    return [[a[3]-a[2],b[2]-b[1],c[1]-b[1]],[a[7]-a[6],b[6]-b[5],c[5]-b[5]]]
def check():
    a=[0,0,10,7,0,0,50,53,3];b=[0,10,9,0,0,51,55,0,0];c=[0,8,0,0,0,54,0,0,0]
    assert paths([a,b,c])==[[-3,-1,-2],[3,4,3]]
def run(table,levels,out):
    check();t=table.read_bytes();s=levels.read_bytes()
    expected=dict(json.loads(t))["2021-07"]
    a=json.loads(s)
    assert len(a)==3 and all(len(x)==9 and all(isinstance(z,int) for z in x) for x in a)
    v=paths(a)
    results={}
    for i,k in enumerate(("NSA","SA")):
        row=expected[6:9] if i==0 else expected[:3]
        results[k]=dict(direct_two=v[i][:2],stage3_carry_forward=v[i][2],
          direct_matches=[x==y for x,y in zip(v[i][:2],row[:2])],conditional_matches=v[i][2]==row[2],
          revision_steps=[v[i][1]-v[i][0],v[i][2]-v[i][1]])
    assert all(all(x["direct_matches"]) for x in results.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      table_sha256=sha256(t).hexdigest(),normalized_rows_sha256=sha256(s).hexdigest(),
      evidence=[dict(url=BASE+"empsit_"+d+".htm",line=l) for d,l in zip(DATES,LINES)],results=results,
      third_stage_missing_june_in_october=True,availability_receipt_proven=False,trained=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(*map(Path,sys.argv[1:]))
