from pathlib import Path
import numpy as np,re,json,hashlib
REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'), 'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')}
def members():
    out={}
    for k,(b,p,_,_) in REFS.items():
        choices=[]
        for f in Path('.').glob(p+'*/a/private_predictions.npz'):
            m=re.fullmatch(p+r'(\d+)',f.parts[0])
            if not m:continue
            # Open time coordinates before digesting the full file.
            with np.load(f,allow_pickle=False) as z:
                if 't' not in z or any(q not in z for q in ('y','prior','base','cross','adjustable')):continue
                t=z['t']
            if t.ndim!=1 or not len(t) or t.min()<1483228800 or t.max()>=1640995200:continue
            choices.append(dict(id=int(m[1]),bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        out[k]=dict(reference=b,candidates=sorted(choices,key=lambda a:a['id']))
    return out
if __name__=='__main__':print(json.dumps(members(),separators=(',',':')))
