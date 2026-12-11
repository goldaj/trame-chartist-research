from datetime import datetime
import sys,json
for path in sys.argv[1:]:
    due=[];q=[]; settled=[]
    for line in open(path,'rb'):
        if not line.strip():continue
        stamp,data=line.split(b" ",1)
        ts=datetime.fromisoformat(stamp.decode().replace("Z","+00:00"))
        x=json.loads(data)
        for a in x.get("data",[]):
            if a.get("symbol")!="XBTUSD":continue
            if x["table"]=="instrument":
                if "fundingTimestamp" in a:due.append(ts)
                if "fundingRate" in a:q.append(ts)
            if x["table"]=="funding":
                settled.append(datetime.fromisoformat(a["timestamp"].replace("Z","+00:00")))
    print(dict(rate_count=len(q),due_before_all_rates=bool(q) and due[0]<min(q),furthest_rate_delay_s=(max(q)-due[0]).total_seconds() if q else None,settlement_to_new_due_field_s=(due[0]-settled[0]).total_seconds()))
