import json,decimal,re,hashlib,subprocess,sys
from pathlib import Path
D=Path(sys.argv[1]);names=json.load(open(sys.argv[2]))["verified"];r=json.load(open(D/"ten_year.json"))["data"];source={x["pdf_filenm_comp_results"]:x for x in r};out=[]
for name in names:
    f=D/name;x=source[name];s=subprocess.check_output(["pdftotext","-layout",str(f),"-"],text=True)
    eq={}
    for label,field in [("Primary Dealer","primary_dealer_accepted"),("Direct Bidder","direct_bidder_accepted"),("Indirect Bidder","indirect_bidder_accepted"),("Total Competitive","comp_accepted")]:
        p=re.search(r"^\s*"+label+r"\s*\d*\s*\$([\d,]+)\s+\$([\d,]+)",s,re.M)
        eq[field]=None if p is None else decimal.Decimal(p.group(2).replace(",",""))==decimal.Decimal(x[field])
    out.append(dict(file=name,sha=hashlib.sha256(f.read_bytes()).hexdigest(),matches=eq))
print(json.dumps(out,indent=2))
