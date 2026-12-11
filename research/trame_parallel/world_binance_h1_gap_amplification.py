from pathlib import Path
from collections import Counter
import numpy as np
from research.token_grammar.venueglyph_h1 import tape

def run():
    b,pins,inv=tape(Path("crossvenue02"))
    stamp=lambda s:int(np.datetime64(s,"s").astype(int))
    D=86400
    H=3600
    d=np.arange(stamp("2020-01-01"),stamp("2022-01-01"),D)
    assert max(b)<=stamp("2022-01-01")
    full=lambda y:all((y-i*H) in b for i in range(24))
    keep={int(y):full(y) for y in np.arange(d[0]-33*D,d[-1]+D,D)}
    missing=Counter(sum(not keep[int(y-j*D)] for j in range(3,34)) for y in d)
    assert missing=={0:402,1:233,2:83,3:13}
    assert sum(keep[int(y)] for y in d)==716
    return dict(origins=len(d),complete_days=716,missing_window=dict(missing),input_pins=len(pins),invalid=inv)

if __name__=="__main__":
    print(run())
