from pathlib import Path
from decimal import Decimal
from datetime import datetime
import hashlib,json,sys
def run(root):
    lo=int(datetime.fromisoformat('2019-01-17T00:00:00+00:00').timestamp())
    pages=[];ids={};sequence=[];cross=[];conflict=0;n=0;last=0
    for i in range(1,4):
        b=(root/f'xbtusd-2019-01-17-page{i}.json').read_bytes()
        z=json.loads(b,parse_float=Decimal);assert not z['error']
        r=z['result'];c=r['last'];assert isinstance(c,str) and int(c)>last
        last=int(c);rr=r['XXBTZUSD']
        assert all(len(row)==7 and lo<=row[2]<lo+2*86400 for row in rr)
        total=len(rr);rr=[row for row in rr if row[2]<lo+86400]
        repeats=0
        for j,row in enumerate(rr):
            k=int(row[6]);n+=1
            if k in ids:
                repeats+=1
                old_page,old_row,old=ids[k]
                same=old==row
                conflict+=not same
                cross.append(dict(old_page=old_page,new_page=i,at_end_of_previous=old_row==999,
                                  at_start_of_new=j==0,exact=same))
                if same:continue
            ids[k]=(i,j,row);sequence.append(row)
        pages.append(dict(page=i,n=len(rr),excluded_other_day=total-len(rr),sha256=hashlib.sha256(b).hexdigest(),repeats=repeats))
    assert conflict==0
    return dict(pages=pages,raw_rows=n,dedup_rows=len(sequence),duplicates=cross,
                surviving_id_gaps=sum(int(b[6])!=int(a[6])+1 for a,b in zip(sequence,sequence[1:])),
                time_backwards=sum(a[2]>b[2] for a,b in zip(sequence,sequence[1:])),
                consecutive_distinct_ids_same_timestamp=sum(a[2]==b[2] for a,b in zip(sequence,sequence[1:])))
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
