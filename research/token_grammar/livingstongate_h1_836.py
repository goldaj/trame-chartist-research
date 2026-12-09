"""Audit printed expectations, not realized Bitcoin or equity prices."""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess

PROTOCOL = "bcfb3da1b851db013a1b09a7f0b99d388007ae4d"
BASE = "https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/livingston-survey"
YEARS = (2015, 2016, 2020, 2021)
MONTHS = {"May": 5, "June": 6, "Jun": 6, "November": 11, "December": 12, "Dec": 12}
num = r"(-?[\d]+(?:\.\d+)?|N\.A\.)"
line = re.compile(r"^\s*(June|Jun\.?|Dec\.?|December)\s+(\d{1,2}),\s+(\d{4})\s+" + num + r"\s+" + num + r"\s*$", re.M)
gdp = re.compile(r"^\s*\d{4} Q\d to \d{4} Q\d\s+" + num + r"\s+" + num, re.M)

def date(m,d,y):
    return datetime(int(y),MONTHS[m.rstrip(".")],int(d)).date()

def audit(folder):
    aggregate=[]
    last_rows={}; last_key=None
    for y in YEARS:
        for mon in ("jun","dec"):
            p=folder/f"{y}_{mon}.pdf"
            text=subprocess.check_output(["pdftotext","-layout",str(p),"-"], text=True)
            a=re.search(r"Release Date:\s+(June|December) (\d{1,2}), (\d{4})",text)
            public=date(*a.groups());assert public.year==y
            b=re.search(r"questionnaire on (May|November) (\d{1,2}).*?before\s+(June|December) (\d{1,2})",text,re.S)
            issued=date(*b.groups()[:2],y);submitted=date(*b.groups()[2:],y)
            section=re.search(r"^\s*S&P 500 Index\s*$([\s\S]+)",text,re.M)[1][:1200]
            rows={date(m,d,yy):(None if prev=="N.A." else float(prev),float(new)) for m,d,yy,prev,new in list(line.findall(section))[:4]}
            first=list(rows.values())
            assert len(first)==4 and first[0][0] and first[1][1]>first[0][1]
            first_prev,first_new=first[0]
            orig=list(gdp.findall(text))[:3]
            assert len(orig)==3 and orig[0][0]!="N.A."
            adjacent=last_key is not None and (mon=="dec" or y==last_key[0]+1)
            shared=[k for k in rows if adjacent and k in last_rows and rows[k][0] is not None]
            assert all(rows[k][0]==last_rows[k][1] for k in shared)
            shifted=[(i.isoformat(),j.isoformat()) for i,v in rows.items() for j,w in last_rows.items()
                     if adjacent and i!=j and (i.year,i.month)==(j.year,j.month) and v[0]==w[1]]
            lag=(public-submitted).days
            assert public>submitted>issued
            url=f"{BASE}/{y}/liv{mon}{str(y)[2:]}.pdf?la=en"
            aggregate.append(dict(url=url,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                release=public.isoformat(),answer_deadline=submitted.isoformat(),questionnaire=issued.isoformat(),
                deadline_to_release_days=lag,sp_same_target_pct=round(100*(first_new/first_prev-1),3),
                sp_new_curve_slope_pct=round(100*(first[1][1]/first_new-1),3),
                gdp_near_revision_pp=round(float(orig[0][1])-float(orig[0][0]),3),
                consecutive_shared_target_matches=len(shared),same_value_shifted_target_dates=shifted))
            last_rows=rows; last_key=(y,mon)
    return dict(protocol=PROTOCOL,implementation_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),records=aggregate)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    a.output.write_text(json.dumps(audit(a.folder),indent=2,sort_keys=True)+"\n")
