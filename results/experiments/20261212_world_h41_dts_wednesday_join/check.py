from datetime import timedelta
from pathlib import Path
from hashlib import sha256
import re,sys,subprocess
from h41_input import token,DAYS,sign
HASHES={'20210630':'064315cf15a7b14229e41516dcf1a1ea26ccf55098f67483d351ba67dc0b44fe','20210707':'a38e856d35d6552cadfe15f5fc514fbd53b2e49b4821c5bb349cdcfa9238430d','20210714':'f9a9025f2eecec242dcdc209f642ae90964d8d4116f032b4aa915b683b433d40','20210721':'fe058e0098a04dc4b9495810e3a211c7f0e07620b46cbf50646a4ddda1333cd6','20210728':'fe0790fbfddb75c58aaffee74a8f84f6ce2bdcfdf741bbd1fb98733f7425a3b5'}
def main(pdf,html):
    level=[];gap=[]
    for d in DAYS:
        pub,rows,_=token(html/f'{d}.htm',d)
        wed=pub-timedelta(days=1);k=wed.strftime('%Y%m%d')
        assert wed.weekday()==2 and pub.weekday()==3
        f=pdf/f'{k}.pdf';assert sha256(f.read_bytes()).hexdigest()==HASHES[k]
        txt=subprocess.check_output(['pdftotext','-layout',f,'-'],text=True,timeout=5)
        first=re.split(r'TABLE II\s*[-–]',txt,maxsplit=1)[0]
        assert f'Wednesday, {wed:%B} {wed.day}, {wed:%Y}' in first and 'Closing' in first
        lines=re.findall(r'^\s*Federal Reserve Account\s+\$\s*([0-9,]+)',first,re.M)
        assert len(lines)==1 and re.search(r'4:00 p\.m\.\s+the following business\s+day',txt,re.I)
        avg,_,_,point=rows['tga'];value=int(lines[0].replace(',',''))
        level.append((value,point,avg))
        # The next business day after each Wednesday here is the observed Thursday edition.
        db=wed+timedelta(days=2);fb=pub+timedelta(days=2)
        assert fb-db==timedelta(days=1)
        gap.append(abs(value-avg)/value)
    print('point match at one million',sum(abs(v-x)<=1 for v,x,_ in level),'average match',sum(abs(v-a)<=1 for v,_,a in level))
    print('abs avg gap range pct',min(gap)*100,max(gap)*100)
    for k in (1,2):
        print('directions differ from DTS',k,sum(sign(b[k]-a[k])!=sign(b[0]-a[0]) for a,b in zip(level,level[1:])))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
