"""Audit whether the April 1 vintage hole persists, with wide-window controls."""
import argparse,csv,io,json
from datetime import date
from decimal import Decimal,InvalidOperation
from hashlib import sha256
from pathlib import Path
from research.token_grammar.rrpholbound_h1 import D,LO,STEM,inspect
PROTOCOL="b903c8d030dc35d04c2e2dd0767bb68d89fed80b"
DATES="2021-04-07 2021-04-08 2021-04-12 2021-04-16 2021-04-30 2021-06-30".split()
WIDE={"2021-04-08","2021-06-30"}
END=date(2021,4,7)
PRIOR="2021-04-06"

def sha(b):return sha256(b).hexdigest()

def validate(b,v,amount,end):
    if not b or len(b)>32768:return inspect(b,v,amount)
    rows=csv.reader(io.StringIO(b.decode("utf-8-sig",errors="replace")))
    col="RRPONTSYD_"+v.strftime("%Y%m%d")
    row=next(rows,[])
    if row not in (["observation_date",col],["DATE",col]):
        return "wrong_or_missing_header",0,None
    keep=[row];seen=set()
    try:
        for cols in rows:
            if len(cols)!=2:return "malformed_row",0,None
            d=date.fromisoformat(cols[0])
            if not LO<=d<=min(v,end) or d in seen:return "out_of_vintage_or_duplicate",0,None
            if cols[1] not in ("",".") and not Decimal(cols[1]).is_finite():return "invalid_value",0,None
            seen.add(d)
            if d<=D:keep.append(cols)
    except (ValueError,TypeError,InvalidOperation):
        return "invalid_value",0,None
    stream=io.StringIO();csv.writer(stream).writerows(keep)
    status,n,latest=inspect(stream.getvalue().encode(),v,amount)
    return status,n,latest

def positive_control(b):
    if not b or len(b)>32768:return False
    try:
        for row in list(csv.reader(io.StringIO(b.decode("utf-8-sig",errors="replace"))))[1:]:
            if len(row)==2 and LO<=date.fromisoformat(row[0])<D and row[1] not in ("","."):
                if Decimal(row[1]).is_finite() and Decimal(row[1])>0:return True
    except (ValueError,InvalidOperation):pass
    return False

def checks():
    v=date(2021,4,8)
    b=b"observation_date,RRPONTSYD_20210408\n2021-03-31,1\n2021-04-01,.\n2021-04-05,2\n"
    assert positive_control(b) and validate(b,v,Decimal(2)*10**9,END)[0]=="observation_absent"
    assert validate(b,v,Decimal(2)*10**9,D)[0]=="out_of_vintage_or_duplicate"
    assert validate(b.replace(b"04-01,.",b"04-01,2"),v,Decimal(2)*10**9,END)[0]=="equal"

def run(folder,root):
    checks()
    previous=(root/"exotic439/metrics.json").read_bytes()
    old=json.loads(previous)
    assert old["bounds"]["absence_through_verified_before_match"]==PRIOR
    raw=(root/"exotic418/private/body").read_bytes()
    assert sha(raw)==old["ny_fed_archive_sha256"]
    c=[r for r in json.loads(raw)["repo"]["operations"] if r["operationDate"]==str(D) and r["operationType"]=="Reverse Repo" and r["term"]=="Overnight" and not r["note"]]
    assert len(c)==1
    amount=Decimal(c[0]["totalAmtAccepted"])
    out={}
    for v in DATES:
        for ext in (["",".wide"] if v in WIDE else [""]):
            e=END if ext else D
            f=folder/f"{v}{ext}.csv"; b=f.read_bytes() if f.exists() else b""
            result,n,last=validate(b,date.fromisoformat(v),amount,e)
            ctrl=positive_control(b)
            if result in ("equal","different","observation_absent") and not ctrl:result="no_positive_control"
            out[v+ext]=dict(status=result,bytes=len(b),sha256=sha(b),positive_prior_value=ctrl,
                source=f"{STEM}&cosd={LO}&coed={e}&vintage_date={v}&revision_date={v}",
                latest_observation_date_through_april1=last,rows_through_april1=n)
    return dict(cycle="H1-441",protocol=PROTOCOL,fit=False,publication_hour_qualified=False,
        observation_date=str(D),prior_audit_sha256=sha(previous),ny_fed_archive_sha256=sha(raw),
        earliest_exact_sample=min((v for v in DATES if out[v]["status"]=="equal"),default=None),
        narrow_wide_agree={v:out[v]["status"]==out[v+".wide"]["status"] and
                out[v]["status"] in ("equal","different","observation_absent") for v in sorted(WIDE)},
        results=out,implementation_sha256=sha(Path(__file__).read_bytes()))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path);p.add_argument("root",type=Path)
    a=p.parse_args()
    print(json.dumps(run(a.folder,a.root),indent=2,sort_keys=True))
