from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="8a28659930485a58a0106631cbf924f8037334a64fb115e01bb214b27c097e7a"
s=src.read_text()
a=s.index('for yr in (2020,2021):');b=s.index('    assert not np.any(T&m)',a)
s=s[:a]+'''grid=[(era,lo,hi) for era in ('2010','2019') for lo,hi in
      [('2019','2020'),('2020','2021'),('2021','2022'),('2019','2022')]]
grid.append(('2010','2010','2019'))
for era,lo,hi in grid:
    a,b=np.datetime64(lo),np.datetime64(hi)
    first=int(np.searchsorted(date,np.datetime64(era)));T=i+1<first-20;m=(date[i+1]>=a)&(date[i+1]<b)
    use=np.flatnonzero(T)[-1200:];assert len(use)==1200
    T=np.isin(np.arange(len(i)),use)
'''+s[b:]
s=s.replace("O[yr]=dict(train=int(T.sum()),n=int(m.sum()),","O[(era+'-train/'+lo+'–'+str(int(hi)-1))]=dict(train=int(T.sum()),n=int(m.sum()),first_train=str(date[i[T][0]+1]),last_train=str(date[i[T][-1]+1]),")
exec(compile(s,str(src),'exec'))
