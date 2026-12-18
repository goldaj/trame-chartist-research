import json
from pathlib import Path
import sys
from gate import known_record
f=json.loads(Path(sys.argv[1]).read_text())
for row in f["observations"]:
    assert row["available_at"] is None
    assert known_record([row],"2021-12-31T23:59:59Z",max_age_days=3000) is None
assert known_record([f["version_exception"]],"2019-04-04T22:00Z") is None
# The following timestamps are artificial unit tests, not historical proof.
old={"observation_date":"2019-03-26","available_at":"2019-03-29T15:30-04:00",
     "version_id":"v0","receipt_source":"synthetic original","value":10}
new={**old,"available_at":"2019-04-03T17:00-04:00","version_id":"v1",
     "version_not_before_date":"2019-04-03","receipt_source":"synthetic revision","value":20}
assert known_record([new,old],"2019-04-03T20:59Z")[0]["value"]==10
assert known_record([new,old],"2019-04-03T21:00Z")[0]["value"]==20
assert known_record([new,old],"2019-04-03T21:00Z",max_age_days=3) is None
assert known_record([old,{**new,"available_at":old["available_at"]}],"2019-04-02T18:00Z")[0]["value"]==10
assert known_record([old,{**old,"value":11}],"2019-04-02T18:00Z") is None
assert known_record([old],"2019-04-02T18:00") is None
assert known_record([old],"2022-01-01T00:00Z",max_age_days=5000) is None
print("version, timing and closed-reserve fixtures passed")
