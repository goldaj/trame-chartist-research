import csv, hashlib, json, sys
from pathlib import Path
pins=['cc0e0f10de718d6235ffdb1ae8ea4e5d2df6387d72837da9b34c4513f0fdcdb8','a5dd930f45cbdc8bb82392722f36228b61daf5152946eb6bfadb7ac6b4e13427']
D=[]
for file,sha in zip(sys.argv[1:],pins,strict=True):
 f=Path(file)
 assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 d=dict((a,b) for a,*b in list(csv.reader(f.open()))[1:])
 assert len(d)==1305 and all('2017-01-01'<=v<'2022-01-01' for v in d)
 D.append(d)
assert D[0].keys()==D[1].keys()
import math,statistics
def sign(a):return (a>0)-(a<0)
def y(d,k):
 p=1-d*k/360
 assert p>0
 return d/p,math.expm1(-(365/k)*math.log(p))
out={}
for i,name in enumerate(['AA financier','AA non financier','AA adossé à des actifs']):
 acc={q:{'strict_oppositions':0,'neutral_changes':0,'n':0,'shifts_bp':[]} for q in ['simple360','eff365']}
 for k in sorted(D[0]):
  x=[d[k][i] for d in D]
  if '.' in x:continue
  a,b=(float(j)/100 for j in x)
  # integer hundredths of the published percent for exact neutral status
  s=sign(round((b-a)*10000))
  for j,m in enumerate(acc.values()):
   slope=y(b,90)[j]-y(a,30)[j]
   m['strict_oppositions']+=int(s*sign(slope)<0)
   m['neutral_changes']+=int((s==0)!=(sign(slope)==0))
   m['n']+=1
   m['shifts_bp'].append(10000*(slope-(b-a)))
 for m in acc.values():
  x=m.pop('shifts_bp');m['median_abs_shift_bp']=statistics.median(map(abs,x));m['max_abs_shift_bp']=max(map(abs,x))
 out[name]=acc
print(json.dumps(out,ensure_ascii=False))
