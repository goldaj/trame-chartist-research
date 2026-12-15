from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from datetime import datetime,date,timedelta
from openpyxl import load_workbook
import csv,sys,json,hashlib
import numpy as np
pins=['6a0723a0b034129ab9e4b8acf9903ba1605f74b4f941a26eed1a7da9c68e503c',
      'db7121bad2f88373dc5299c278eda9e1410c3f06202ce9d7e8a609cae0c0fc72',
      'd160c985f3bdbffb3a74acef306378c5ac8335768584d0e7763480bb08e97e4f']
p,a,b=map(Path,sys.argv[1:4])
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (p,a,b)]==pins
with ZipFile(p) as z:
    names=z.namelist()
    assert len(names)==3 and len(set(names))==3
    W={}
    for n in names:
        w=load_workbook(BytesIO(z.read(n)),read_only=True,data_only=True)
        W[n]=w.sheetnames
        if 'Overview' not in n:continue
        f=w['Chart 1'];head=next(f.iter_rows(min_row=7,max_row=7,min_col=9,max_col=11,values_only=True))
        assert head[0]=='Date' and head[2]=='CISS, two-week moving averages'
        R={}
        for x in f.iter_rows(min_row=8,min_col=9,max_col=11):
            d,v=x[0].value,x[2].value
            if not isinstance(d,datetime) or not isinstance(v,(int,float)):continue
            t=d.date();assert t<date(2020,5,26) and t.weekday()==4 and t not in R
            assert 0<=v<=1 and x[2].number_format=='0.00'
            R[t]=float(v)
assert not any('2.3' in s for sheets in W.values() for s in sheets)
def get(f):
    with f.open() as h:
        return {date.fromisoformat(x['TIME_PERIOD']):float(x['OBS_VALUE']) for x in csv.DictReader(h)}
L,N=get(a),get(b);C=sorted(set(R)&set(L)&set(N))
seed=timedelta(days=7)
C=[d for d in C if d-seed in L and d-seed in N]
A=np.array([R[d] for d in C]);out={}
for name,F in [('legacy',L),('new',N)]:
    for rule in ('raw','mean2'):
        q=np.array([F[d] if rule=='raw' else (F[d]+F[d-seed])/2 for d in C])
        out[name+'_'+rule]=dict(exact4=int(sum(np.round(A,4)==np.round(q,4))),max_delta=float(np.max(abs(A-q))),
            median_abs_delta=float(np.median(abs(A-q))),avg_abs_delta=float(np.mean(abs(A-q))),
            sign_agree=int(sum(np.sign(np.diff(A))==np.sign(np.diff(q)))),n_variations=len(C)-1)
print(json.dumps(dict(pins=pins,chart_n=len(R),first=str(min(R)),last=str(max(R)),exact_panel_2_3=False,
    overlap=len(C),first_compared=str(min(C)),last_compared=str(max(C)),comparison=out),indent=2))
