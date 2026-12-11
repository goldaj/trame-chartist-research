from collections import Counter
import csv,gzip,sys,json
H=3600*10**6
for p in sys.argv[1:]:
    count=Counter(); last=None; began=None
    with gzip.open(p,"rt") as f:
        for x in csv.DictReader(f):
            r,s,q,fwd=(int(x["local_timestamp"]),int(x["funding_timestamp"]),x["funding_rate"],x["predicted_funding_rate"])
            assert 0<r<s<1640995200*10**6 and s-r<=8*H
            if last:
                assert r>=last[0]
                if s==last[1] and q!=last[2]:
                    count["changed_same_due"]+=1
                    since=r-began
                    count["at_most_one_second_after_due_field_changed"]+=since<=10**6
                    count["after_first_minute"]+=since>60*10**6
                    count["late"]+=s-r<H
                    count["max_us_after_due_field_changed"]=max(count["max_us_after_due_field_changed"],since)
            if last is None or s!=last[1]:began=r
            last=(r,s,q,fwd)
    print(json.dumps(dict(count)))
