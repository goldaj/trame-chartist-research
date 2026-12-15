import zipfile,csv,io,json,hashlib,sys
from pathlib import Path
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
data={};D={}
for m in range(1,13):
    p=Path(sys.argv[1])/f'PAXGUSDT-1h-2021-{m:02}.zip';b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==Path(str(p)+'.CHECKSUM').read_text().split()[0].lower()
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        files=[x for x in z.namelist() if x.endswith('.csv')];assert len(files)==1
        for a in csv.reader(io.StringIO(z.read(files[0]).decode())):
            if not a[0].isdigit():continue
            t=int(a[6])+1;assert t<1640995200001
            if t==1640995200000:continue
            if t%3600000 or t!=int(a[0])+3600000 or int(a[0])%3600000:continue
            assert t not in data
            v=Decimal(a[4]);data[t]=(v,int(a[8]),Decimal(a[5]))
for t,(v,n,w) in data.items():
    d=datetime.fromtimestamp(t/1000,timezone.utc).strftime('%Y-%m')
    q=D.setdefault(d,Counter());q['closes']+=1;q['whole_closes']+=v==v.to_integral_value()
    if t+3600000 in data:
        z,k,u=data[t+3600000];q['adjacent']+=1
        if z==v:q['ties']+=1;q['ties_zero_trades']+=k==0;q['ties_zero_volume']+=u==0
print(json.dumps(D,indent=2))
