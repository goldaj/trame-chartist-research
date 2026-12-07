"""Audit the two first October H.4.1 editions per year, 2017–21."""
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timedelta
import argparse,json,re
from research.s3r_d1.fedsheethol_d1_351 import plain,number
PROTOCOL="038862f373dcec8daa2acaeb45fe8dfea5fccd3f"
INDEX="https://www.federalreserve.gov/releases/h41/"
CAP=393216
CATALOG="fcb4148581226a4608fad497a2859ebc704caa11113989975d51fa383a0b6d07"

def digest(data): return sha256(data).hexdigest()

def extract(raw,pub):
    s=raw.decode(errors="replace")
    if len(raw)==0: raise ValueError("archive vide")
    if len(raw)>CAP: raise ValueError("plafond dépassé")
    if f"Release Date: {pub:%A, %B} {pub.day}, {pub:%Y}" not in plain(s):
        raise ValueError("date d'édition non reconnue")
    table1=[];table5=[]
    for table in re.findall(r"<table\b[^>]*>.*?</table>",s,re.S|re.I):
        p=plain(table)
        if p.startswith("Reserve Bank credit, related items, and reserve balances") and "Averages of daily figures" in p and "General Account" in p: table1.append(table)
        if p.startswith("Assets, liabilities, and capital Eliminations from consolidation") and "Total assets" in p: table5.append(table)
    if len(table1)!=1 or len(table5)!=1:
        raise ValueError(f"tables complètes 1/5 ambiguës ou absentes : {len(table1)}/{len(table5)}")
    def observed(table):
        m=re.search(r"Wednesday ((?:Sep|Oct) \d+, 20\d{2})",plain(table[:26000]))
        if m is None: raise ValueError("mercredi absent")
        d=datetime.strptime(m[1],"%b %d, %Y")
        if d.weekday()!=2 or not 1<=(pub-d).days<=7: raise ValueError("mercredi incohérent")
        return d
    wed=observed(table1[0])
    if observed(table5[0])!=wed: raise ValueError("mercredis différents")
    found={};labels={}
    for i,table in zip((1,5),(table1[0],table5[0])):
        for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>",table,re.S|re.I):
            cells=[plain(x) for x in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>",row,re.S|re.I)]
            if not cells: continue
            label=cells[0]
            key=("assets" if label=="Total assets" else None) if i==5 else (
                  "tga" if label in ("Treasury, General Account","U.S. Treasury, General Account") else
                  "reserves" if label=="Reserve balances with Federal Reserve Banks" else
                  "reverse_repo" if re.fullmatch(r"Reverse repurchase agreements( \d+)?",label) else None)
            if not key: continue
            if len(cells)!=5 or key in found: raise ValueError("schéma ou unicité : "+key)
            found[key]=[number(x) for x in (cells[2:] if i==5 else cells[1:])];labels[key]=label
    if set(found)!={"assets","reserves","reverse_repo","tga"}:
        raise ValueError("lignes manquantes : "+str(sorted({"assets","reserves","reverse_repo","tga"}-set(found))))
    return wed,found,labels

def run(folder,registry):
    raw=registry.read_bytes();assert digest(raw)==CATALOG
    years={int(y["yearValue"]):sorted(d for m in y["Months"] for d in m["Dates"] if d[4:6]=="10")[:2] for y in json.loads(raw) if 2017<=int(y["yearValue"])<=2021}
    assert sorted(years)==list(range(2017,2022))
    pages={};pairs={}
    for year,dates in sorted(years.items()):
        ok=[]
        for d in dates:
            pub=datetime.strptime(d,"%Y%m%d")
            f=folder/f"{d}.htm";b=f.read_bytes() if f.exists() else b""
            info=dict(source=INDEX+d+"/h41.htm",sha256=digest(b),bytes=len(b),
                      html_closed=b"</html>" in b.lower(),passed=False)
            try:
                wed,values,labels=extract(b,pub)
                info.update(passed=True,wednesday=wed.date().isoformat(),
                            usable_date_utc=(pub+timedelta(days=2)).date().isoformat(),labels=labels)
                ok.append((wed,values))
            except ValueError as e: info["reason"]=str(e)
            pages[d]=info
        if len(ok)!=2: continue
        (a,p),(b,q)=ok
        check={k:q[k][0]-p[k][0]-q[k][1] for k in ("reserves","reverse_repo","tga")} if (b-a).days==7 else None
        pairs[year]=dict(wednesday_gap_days=(b-a).days,delta_residual_usd_millions=check,
          passes_rounding=check is not None and max(map(abs,check.values()))<=1,
          second_vs_first_wednesday_ratio_minus_one={k:q[k][0 if k=="assets" else 3]/p[k][0 if k=="assets" else 3]-1 for k in q})
    assert len(pages)==10 and all(d[4:6]=="10" for d in pages)
    passed=[d for d in sorted(pages) if pages[d]["passed"]]
    if passed:
        d=passed[0]
        b=(folder/f"{d}.htm").read_bytes()
        for bad,date_key in ((b[:1024],d),(b,next(j for j in pages if j!=d))):
            try:extract(bad,datetime.strptime(date_key,"%Y%m%d"))
            except ValueError:pass
            else:raise AssertionError("invalid test accepted")
    return dict(cycle="D1-361",protocol=PROTOCOL,fit=False,catalog_sha256=CATALOG,pages=pages,pairs=pairs,
      n_qualified=sum(x["passed"] for x in pages.values()),implementation_sha256=digest(Path(__file__).read_bytes()))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path);p.add_argument("registry",type=Path)
    a=p.parse_args();print(json.dumps(run(a.folder,a.registry),sort_keys=True,indent=2))
