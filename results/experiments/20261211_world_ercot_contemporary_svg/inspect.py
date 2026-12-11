from pathlib import Path
import xml.etree.ElementTree as ET
import hashlib,sys
from collections import Counter
for s in sys.argv[1:]:
 p=Path(s);b=p.read_bytes();assert len(b)<1500000
 x=ET.fromstring(b)
 print(p.name,len(b),hashlib.sha256(b).hexdigest(),
       Counter(t.tag.rpartition('}')[-1] for t in x.iter()))
