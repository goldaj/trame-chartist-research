from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
import re,sys
from html import unescape
DAYS={
 '20210701':'172a24aba57c4dc0baa89aaa5115f8c2f5daaf261885025e2338352f5f26e3f2',
 '20210708':'9eea4d82a1e894075c763ae4faf4194ec1dc74a2711e32760e47865aedce8869',
 '20210715':'9e96ca268dea1fd7c4e2bdc02afa17a4214c53dc3c5ba0e7ae2b238b09a9d1cd',
 '20210722':'7bc29218089b07c9c98dba8c62ade4575ffd8b7027d03b59300291a349c98b43',
 '20210729':'a1eccd639b6b776a64be77d49236298835998e4a772c0e64dfd522e45e2e72ef'}
def plain(x):return ' '.join(unescape(re.sub(r'<[^>]+>',' ',x)).split())
def sign(x):return (x>0)-(x<0)
def token(p,d):
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==DAYS[d] and b'</html>' in raw.lower()
    s=raw.decode(errors='replace');pub=datetime.strptime(d,'%Y%m%d')
    wed=pub-timedelta(days=1);wd=f'{wed:%b} {wed.day}, {wed:%Y}'
    name=f'{pub:%B} {pub.day}, {pub:%Y}'
    tables=re.findall(r'<table\b[^>]*>.*?</table>',s,re.S|re.I)
    title=[x for x in tables if 'id="t1r1"' in x]
    assert len(title)==1 and name in plain(title[0])
    t=[x for x in tables if 'id="t2c2"' in x or 'id="t3c2"' in x]
    assert len(t)==2 and all('Wednesday '+wd in plain(x) for x in t)
    h=' '.join(plain(s[:s.index(title[0])]).split())
    clock=bool(re.search(r'4:30 P\.M\.\s+E\s*astern Time',h,re.I))
    found={}
    for table in t:
        for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>',table,re.S|re.I):
            th=re.search(r'<th\b[^>]*>(.*?)</th>',row,re.S|re.I)
            if not th:continue
            label=re.sub(r' \d+$','',plain(th[1]))
            keys={'Securities held outright':'held','U.S. Treasury, General Account':'tga','Reverse repurchase agreements':'rrp','Reserve balances with Federal Reserve Banks':'reserves'}
            if label not in keys:continue
            cells=re.findall(r'<td\b[^>]*>(.*?)</td>',row,re.S|re.I)
            assert len(cells)==4 and keys[label] not in found
            a=[int(plain(x).replace(' ','').replace(',','').replace('−','-')) for x in cells]
            found[keys[label]]=a
    assert len(found)==4
    return pub,found,clock
def main(p):
    rows=[token(p/f'{d}.htm',d) for d in DAYS]
    print('clock printed',sum(r[2] for r in rows))
    for pub,r,clock in rows:
        print(pub.date(),(pub+timedelta(days=2)).date(),clock)
    names=list(rows[0][1]);disagree={k:0 for k in names};proxy=[0,0];checks=0
    for (dp,a,_),(d,b,_) in zip(rows,rows[1:]):
        assert d-dp==timedelta(days=7)
        for k in names:
            assert abs(b[k][0]-a[k][0]-b[k][1])<=1
            disagree[k]+=sign(b[k][0]-a[k][0])!=sign(b[k][3]-a[k][3]);checks+=1
        for j,c in enumerate((0,3)):
            delta={k:b[k][c]-a[k][c] for k in names}
            proxy[j]+=sign(delta['held']-delta['rrp']-delta['tga'])!=sign(delta['reserves'])
    print('reconciled',checks,'average vs Wednesday',disagree,'proxy vs reserves',proxy)
if __name__=='__main__':main(Path(sys.argv[1]))
