import csv, io, json, zipfile
from collections import Counter
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
FIRST=1598918400
END=1640995200

def assets(folder,symbol):
    out={};pins={}
    for path in sorted(folder.glob(symbol+'-1h-202[01]-*.zip')):
        data=path.read_bytes()
        pin=Path(str(path)+'.CHECKSUM').read_text().split()[0].lower()
        assert sha256(data).hexdigest()==pin
        pins[path.name]=pin
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            assert len(z.namelist())==1
            r=csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))
            for row in r:
                if row[0].lower() in ('open_time','opentime'): continue
                start,end=int(row[0]),int(row[6])
                t=(end+1)//1000
                if not FIRST<=t<END:continue
                if start%(H*1000) or end!=start+H*1000-1:continue
                assert t not in out
                out[t]=tuple(float(row[i]) for i in [1,4,5])
    assert pins
    return out,pins

