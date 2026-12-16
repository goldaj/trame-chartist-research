from pathlib import Path
from hashlib import sha256
import re,sys,json
cal,index=[Path(x).read_bytes() for x in sys.argv[1:]]
links=sorted(set(re.findall(rb'data-release-date="(2021-12-[0-9]{2})"',index)))
assert links==[b"2021-12-01",b"2021-12-07",b"2021-12-09",b"2021-12-15",b"2021-12-16",b"2021-12-23"]
bad=b'vs=2025-01-01' in cal
assert bad
print(json.dumps({"index_sha256":sha256(index).hexdigest(),"calendar_sha256":sha256(cal).hexdigest(),"calendar_used_wrong_start":bad,"edition_dates":[x.decode() for x in links]},indent=2))
