"""BLS quarterly pinned release panels joined to validated tri-market windows."""
import json,sys,numpy as np
from pathlib import Path
from collections import Counter
from datetime import datetime
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
PANELS=json.loads("[{\"sha\":\"2f0c586ff351ba89783be34c33590fe4e990a7a1\",\"data\":[{\"reference\":\"2021-01\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_02052021.htm\",\"release\":\"USDL-21-0158\",\"participation\":61.4,\"unemployment\":6.3,\"payroll_k\":49,\"delta_participation\":null,\"delta_unemployment\":null,\"participation_table_C_adjusted\":-0.1,\"gate\":\"2021-02-05T14:30:00.000Z\"},{\"reference\":\"2021-02\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_03052021.htm\",\"release\":\"USDL-21-0365\",\"participation\":61.4,\"unemployment\":6.2,\"payroll_k\":379,\"delta_participation\":0,\"delta_unemployment\":-0.1,\"participation_table_C_adjusted\":null,\"gate\":\"2021-03-05T14:30:00.000Z\"},{\"reference\":\"2021-03\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_04022021.htm\",\"release\":\"USDL-21-0582\",\"participation\":61.5,\"unemployment\":6,\"payroll_k\":916,\"delta_participation\":0.1,\"delta_unemployment\":-0.2,\"participation_table_C_adjusted\":null,\"gate\":\"2021-04-02T13:30:00.000Z\"}]},{\"sha\":\"bc632f695ae94aa3d101948e8ce6240a265fcd01\",\"data\":{\"initial\":[{\"reference\":\"2021-04\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_05072021.htm\",\"release\":\"USDL-21-0816\",\"participation\":61.7,\"unemployment\":6.1,\"payroll_k\":266,\"delta_participation\":0.2,\"delta_unemployment\":0.1,\"participation_table_C_adjusted\":null,\"gate\":\"2021-05-07T13:30:00.000Z\"},{\"reference\":\"2021-05\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_06042021.htm\",\"release\":\"USDL-21-0980\",\"participation\":61.6,\"unemployment\":5.8,\"payroll_k\":559,\"delta_participation\":-0.1,\"delta_unemployment\":-0.3,\"participation_table_C_adjusted\":null,\"gate\":\"2021-06-04T13:30:00.000Z\"},{\"reference\":\"2021-06\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_07022021.htm\",\"release\":\"USDL-21-1224\",\"participation\":61.6,\"unemployment\":5.9,\"payroll_k\":850,\"delta_participation\":0,\"delta_unemployment\":0.1,\"participation_table_C_adjusted\":null,\"gate\":\"2021-07-02T13:30:00.000Z\"}],\"revisions\":[{\"reference\":\"2021-04\",\"gate\":\"2021-06-04T13:30:00.000Z\",\"payroll_k\":278,\"source\":\"https://www.bls.gov/news.release/archives/empsit_06042021.htm\"},{\"reference\":\"2021-04\",\"gate\":\"2021-07-02T13:30:00.000Z\",\"payroll_k\":269,\"source\":\"https://www.bls.gov/news.release/archives/empsit_07022021.htm\"},{\"reference\":\"2021-05\",\"gate\":\"2021-07-02T13:30:00.000Z\",\"payroll_k\":583,\"source\":\"https://www.bls.gov/news.release/archives/empsit_07022021.htm\"}]}},{\"sha\":\"5bb5613511094d4c754b9ae7012b28e5385849da\",\"data\":{\"initial\":[{\"reference\":\"2021-07\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_08062021.htm\",\"release\":\"USDL-21-1434\",\"participation\":61.7,\"unemployment\":5.4,\"payroll_k\":943,\"delta_participation\":0.1,\"delta_unemployment\":-0.5,\"participation_table_C_adjusted\":null,\"gate\":\"2021-08-06T13:30:00.000Z\"},{\"reference\":\"2021-08\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_09032021.htm\",\"release\":\"USDL-21-1571\",\"participation\":61.7,\"unemployment\":5.2,\"payroll_k\":235,\"delta_participation\":0,\"delta_unemployment\":-0.2,\"participation_table_C_adjusted\":null,\"gate\":\"2021-09-03T13:30:00.000Z\"},{\"reference\":\"2021-09\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_10082021.htm\",\"release\":\"USDL-21-1799\",\"participation\":61.6,\"unemployment\":4.8,\"payroll_k\":194,\"delta_participation\":-0.1,\"delta_unemployment\":-0.4,\"participation_table_C_adjusted\":null,\"gate\":\"2021-10-08T13:30:00.000Z\"}],\"revisions\":[{\"reference\":\"2021-07\",\"gate\":\"2021-09-03T13:30:00.000Z\",\"payroll_k\":1053,\"source\":\"https://www.bls.gov/news.release/archives/empsit_09032021.htm\"},{\"reference\":\"2021-07\",\"gate\":\"2021-10-08T13:30:00.000Z\",\"payroll_k\":1091,\"source\":\"https://www.bls.gov/news.release/archives/empsit_10082021.htm\"},{\"reference\":\"2021-08\",\"gate\":\"2021-10-08T13:30:00.000Z\",\"payroll_k\":366,\"source\":\"https://www.bls.gov/news.release/archives/empsit_10082021.htm\"}]}},{\"sha\":\"670096be5d5d618e496f59e1ded081f8bf41b84c\",\"data\":{\"initial\":[{\"reference\":\"2021-10\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_11052021.htm\",\"release\":\"USDL-21-1930\",\"participation\":61.6,\"unemployment\":4.6,\"payroll_k\":531,\"delta_participation\":0,\"delta_unemployment\":-0.2,\"participation_table_C_adjusted\":null,\"gate\":\"2021-11-05T13:30:00.000Z\"},{\"reference\":\"2021-11\",\"original\":\"https://www.bls.gov/news.release/archives/empsit_12032021.htm\",\"release\":\"USDL-21-2075\",\"participation\":61.8,\"unemployment\":4.2,\"payroll_k\":210,\"delta_participation\":0.2,\"delta_unemployment\":-0.4,\"participation_table_C_adjusted\":null,\"gate\":\"2021-12-03T14:30:00.000Z\"}],\"revisions\":[{\"reference\":\"2021-08\",\"gate\":\"2021-11-05T13:30:00.000Z\",\"payroll_k\":483,\"source\":\"https://www.bls.gov/news.release/archives/empsit_11052021.htm\"},{\"reference\":\"2021-09\",\"gate\":\"2021-11-05T13:30:00.000Z\",\"payroll_k\":312,\"source\":\"https://www.bls.gov/news.release/archives/empsit_11052021.htm\"},{\"reference\":\"2021-09\",\"gate\":\"2021-12-03T14:30:00.000Z\",\"payroll_k\":379,\"source\":\"https://www.bls.gov/news.release/archives/empsit_12032021.htm\"},{\"reference\":\"2021-10\",\"gate\":\"2021-12-03T14:30:00.000Z\",\"payroll_k\":546,\"source\":\"https://www.bls.gov/news.release/archives/empsit_12032021.htm\"}]}}]")
def sec(s):return int(datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
def run(sp):
    p=[v["data"] for v in PANELS]; rows=p[0]+sum([v["initial"] for v in p[1:]],[])
    rev=sum([v["revisions"] for v in p[1:]],[])
    assert len(rows)==len(set(r["reference"] for r in rows))==11
    allq=[r|{"t":sec(r["gate"])} for r in rows+rev]
    first=[r|{"t":sec(r["gate"])} for r in rows]
    assert all(r["t"]<END for r in allq)
    h,_,_,_,_=load(Path("gold803/source"));g={t:x for t,x in h.items() if t<END}
    freq=Counter();ages=[];editions=set();validated=set();decouple=set();different_ref=set()
    for a,b,_,_ in inputs(sp):
        if not all(t in g for t in (a,b,a-3600,b-3600)):continue
        freq["tri"]+=1
        series=[r for r in first if r["t"]<=b]
        fake=[r for r in first if r["t"]<=b+86400]
        if (series[-1]["reference"] if series else None)!=(fake[-1]["reference"] if fake else None):freq["changes_if_clock_24h_early"]+=1
        if not series:continue
        q=series[-1];editions.add(q["reference"]);freq["household_level"]+=1
        ages.append((b-q["t"])/86400)
        if q["delta_participation"] is not None and q["delta_unemployment"] is not None:
            validated.add(q["reference"]);freq["household_delta"]+=1
            if q["delta_unemployment"]<0 and q["delta_participation"]<=0:
                decouple.add(q["reference"]);freq["lower_unemp_no_participation_rise"]+=1
        if len(series)<2:continue
        current=[r for r in allq if r["reference"]==series[-2]["reference"]]
        eligible=max((r for r in current if r["t"]<=b),key=lambda r:r["t"])
        invalid=max(current,key=lambda r:r["t"])
        freq["previous_payroll_available"]+=1
        if invalid["payroll_k"]!=eligible["payroll_k"]:
            assert invalid["t"]>b;freq["previous_value_with_future_revision"]+=1
            different_ref.add(eligible["reference"])
    assert freq["tri"]==328 and len(editions)<=11 and ages
    return dict(counts=freq,age_days_median=float(np.median(ages)),age_days_max=float(np.max(ages)),
         visible_release_months=len(editions),valid_delta_months=len(validated),decoupled_months=sorted(decouple),
         future_previous_revision_months=sorted(different_ref),panel_blobs=[v["sha"] for v in PANELS],fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
