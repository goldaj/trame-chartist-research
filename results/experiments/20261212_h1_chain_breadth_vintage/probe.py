from urllib.request import urlopen
from hashlib import sha256
from json import loads
def main():
    root='https://api.github.com/repos/coinmetrics/data/commits?path=csv%2Fbtc.csv'
    for year in (2020,2021):
        with urlopen(f'{root}&until={year}-12-31T23%3A59%3A59Z&per_page=1',timeout=12) as res:
            data=res.read()
        result=loads(data);assert isinstance(result,list) and len(result)<=1
        print(year,len(result),sha256(data).hexdigest())
        if result:
            r=result[0]
            print(r['sha'],r['commit']['author']['date'],r['commit']['committer']['date'])
if __name__=='__main__':main()
