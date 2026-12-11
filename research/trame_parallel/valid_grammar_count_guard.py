import json,re,sys
from pathlib import Path
from collections import Counter
def audit(reg,status):
    rows=[line for line in reg.splitlines() if line.startswith("- ")]
    keys=[re.search(r"\b(?:H1|D1)-\d+\b",row) for row in rows]
    lead=Counter(x.group() for x in keys if x)
    header=re.search(r"^# .*?\b(\d+) grammaires distinctes",reg,re.M)
    number=re.search(r"\*\*(\d+) grammaires distinctes",status)
    rep={k:v for k,v in sorted(lead.items()) if v>1}
    multiple=[]
    for row,key in zip(rows,keys):
        links=re.findall(r"\]\(([^\s]+/REPORT\.md)\)",row)
        if len(links)!=len(set(links)):
            multiple.append(key.group() if key else row[:32])
    n=len(rows)
    h=int(header.group(1)) if header else None
    s=int(number.group(1)) if number else None
    return dict(rows=n,header=h,status=s,aligned=n==h==s,
        no_experiment_key=sum(x is None for x in keys),first_experiment_repeated=rep,repeated_link_within_row=multiple)
def test():
    reg="# Registre : 2 grammaires distinctes\n- H1-1 [a](a/REPORT.md), [a](a/REPORT.md)\n- D1-1"
    x=audit(reg,"- **2 grammaires distinctes**")
    assert x["aligned"] and x["rows"]==2 and x["repeated_link_within_row"]==["H1-1"]
    assert not audit(reg,"- **8 grammaires distinctes**")["aligned"]
def main():
    test()
    r,s=map(lambda p:Path(p).read_text(),sys.argv[1:3])
    x=audit(r,s)
    print(json.dumps(x,indent=2,sort_keys=True))
    raise SystemExit(0 if x["aligned"] else 1)
if __name__=="__main__":main()
