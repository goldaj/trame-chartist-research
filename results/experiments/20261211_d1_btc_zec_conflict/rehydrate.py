import csv,io,json,sys,zipfile,hashlib
from bisect import bisect_right
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
PINS20={"2020-01":"04fbe3b34a9a452331f5416a42dee91c2b79a5e698238a5cc1ed6358124f66ec","2020-02":"9db537ef702d764114fb7b329c389345d6ce614f7a79de3dc77cf2a6ed65103b","2020-03":"25e887a10ad2ee4785f43d19b530562aca1a496307599541f1a39e305822d7f8","2020-04":"1deff1a161e28f450d5a39375acd7cdcc3ea237ab68f471c44be455adc2c3d0b","2020-05":"e3151fe77ca0aab175baa2ca072d07c2ce70611c0a4c48ce8ce275ef254a1b22","2020-06":"c12c07062936adb59dc166a1ff519e1910d133cbc6e16c91564b0707e625269b","2020-07":"0be2dacaee60c6bb24724c23896c192728d79fb553d8f770d948c4c19e18072d","2020-08":"f752e217031f31dab0d67aaa1ff3ad5a58ff0b63a1fd0d975427f21b22c7fdd3","2020-09":"e33ead3edf4b0011baa885c672b774c18f816e8285dcc86ac07e1f3ebf716d4a","2020-10":"14c6cd966101a6a965368c659c767272c4db8c45e920badc2c86f2b008683fe6","2020-11":"f6b7d60cd65282d4db48645e3f84a7ac0469d70b40c5efe503c1aa0797e81921","2020-12":"f5977cfec18e385e62708c6f75d90bb68a1dc9b4feba4395f0edf66e177f7067"}
PINS21={"2021-01":"984ff46e882f7fd89c040d6c8829369b56c112f18f986f5a20a5b6377502ae94","2021-02":"570a30ac98592a40a0984b4a67ff4c89556701244003edd2d30f9a0ba745d225","2021-03":"f5da78d1cb8fd1465c07dc6cdd0c2d41c72d8a47eda8a4be7f06c62db57bd280","2021-04":"20bc6bcfb32e7ad1b175008e5012d48aab75a38d4b0ba22493448efec8040beb","2021-05":"243a5460b05017ae6a1c2acbaca34a181f5cf82c6822cfa14e0d196c27cab919","2021-06":"1d45912e4ec26839c43cb7ca5f6c00b69d6b2b747d6e4e217ffebb81284761bf","2021-07":"be94597f70ffda51f7206dd0b795b542cac1b5e10cb5176d28e4fa6fd46218de","2021-08":"edaa188b4223443135dff7be131d1357592961e26e0fe8c7ab96d4823d6cfdf3","2021-09":"27ccd8b62e3a75b06ace20f68cc54652c190455cf74096d14436856db7db1caf","2021-10":"ba8717c1aca8a7d4490480fc9eca5ed0ebe0b1a6a8ade3dc78eaeeb5fbf59772"}

from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1]);P.mkdir(exist_ok=True,parents=True)
base="https://data.binance.vision/data/spot/monthly/klines/ZECUSDT/1h/"
def fetch(m,h):
 name=f"ZECUSDT-1h-{m}.zip"; p=P/name
 for k in range(2):
  try:
   if p.exists():b=p.read_bytes()
   else:
    with urlopen(base+name,timeout=6) as r:
     assert r.geturl()==base+name
     b=r.read(150_001)
   assert len(b)<=150_000 and hashlib.sha256(b).hexdigest()==h
   p.write_bytes(b);return m
  except (OSError,ValueError,AssertionError):pass
 return None
pins={**PINS20,**PINS21}
with ThreadPoolExecutor(max_workers=4) as ex: v=list(ex.map(lambda item:fetch(*item),pins.items()))
print(json.dumps(dict(received=[x for x in v if x],missing=[m for m,x in zip(pins,v) if not x])))
sys.exit(1 if any(x is None for x in v) else 0)
