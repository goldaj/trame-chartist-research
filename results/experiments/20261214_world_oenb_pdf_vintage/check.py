import hashlib,json,re,subprocess,sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import openpyxl
pdf,xls=map(Path,sys.argv[1:])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f3bcc855d661f8608c3f539e44be054ac75308534c7cc99e6f3275b82e857b4e'
assert hashlib.sha256(xls.read_bytes()).hexdigest()=='d7ee6fea5838bd56150beb1debf5dba264d721cb7bb8c3083069f101e3626cd0'
s=subprocess.check_output(['pdftotext','-layout','-f','13','-l','13',str(pdf),'-'],text=True)
assert 'Veränderung des realen BIP gegenüber dem Vorjahr in %' in s
l=re.findall(r'^\s*KW(\d{2})\s+\([^\n)]+\)\s+([–−-]?\d+,\d)\s+',s,re.M)
old={int(i):D(x.replace('–','-').replace('−','-').replace(',','.')) for i,x in l}
assert len(l)==len(old)==10 and sorted(old)==list(range(12,22))
sheet=openpyxl.load_workbook(xls,data_only=True,read_only=True)['Wochen-BIP-Indikator']
rows=list(sheet.values); assert rows[13][10]=='Gesamtwirtschaft (reales BIP)'
new={int(row[3][2:]):D(str(row[10])).quantize(D('.1'),rounding=ROUND_HALF_UP) for row in rows[14:29]}
assert sorted(new)==list(range(10,25))
w=sorted(old);delta=[new[i]-old[i] for i in w];pair=[(old[i]-old[i-1],new[i]-new[i-1]) for i in w[1:]]
print(json.dumps(dict(overlap=len(w),changed=sum(x!=0 for x in delta),up=sum(x>0 for x in delta),down=sum(x<0 for x in delta),level_inversions=sum(old[i]*new[i]<0 for i in w),slope_inversions=sum(x*y<0 for x,y in pair),slope_ties=sum((x==0)!=(y==0) for x,y in pair),max_abs_delta=float(max(map(abs,delta))))))
