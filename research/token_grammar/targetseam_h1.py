"""Re-score the frozen SURFACETYPE auxiliary rule on official H1 direction."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.priceecho_h1 import source
from research.token_grammar.surfacetype_h1 import grammar,parse,check
from research.token_grammar.wickchoir import read
P="7d4994a2e84bcff9eb0b64cd1aa167fb024f1075"
def run():
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    i=np.minimum(np.searchsorted(ht,t),len(ht)-1);j=np.minimum(np.searchsorted(ht,t-tr.H1),len(ht)-1)
    qualified=(ht[i]==t)&(ht[j]==t-tr.H1)
    np.testing.assert_equal(hx[i,3][qualified]>hx[j,3][qualified],y[qualified])
    target=np.sign(np.round(np.log(hx[i,3]/hx[i,0]),12)).astype(int)+1
    r,surface,_=grammar(a);_,state=parse(r)
    old=Path("exotic486/a/metrics.json");h=old.read_bytes()
    proto=json.loads(h);assert proto["reference_sha256"]==ref
    mo=tr.month(t);adj=np.zeros(len(t),bool);aux=np.full(len(t),-1);majority=aux.copy()
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        past=ok&(t<start-20*tr.H1)
        idx=[np.flatnonzero(past&(surface==g)) for g in (False,True)]
        k=min(map(len,idx))
        if k<360:continue
        matched=[np.isin(np.arange(len(t)),i_[-k:]) for i_ in idx]
        for j,g in enumerate((False,True)):
            ev=ok&(mo==month)&(surface==g)&(ht[i]==t)
            tr0=matched[1-j]&(ht[i]==t)
            if not ev.any():continue
            base=int(np.argmax(np.bincount(target[tr0],minlength=3)))
            counts=np.bincount(3*state[tr0]+target[tr0],minlength=18).reshape(6,3)
            mode=np.where(counts.sum(1)>0,np.argmax(counts,axis=1),base)
            adj|=ev;aux[ev]=mode[state[ev]];majority[ev]=base
    b=proto["auxiliary"]
    assert (int(adj.sum()),int((aux[adj]==target[adj]).sum()),int((majority[adj]==target[adj]).sum()))==(
        b["n"],b["token_correct"],b["majority_correct"])
    def sc(pred):
        y0=y[adj];guess=pred[adj]
        return dict(accuracy=float((guess==y0).mean()),ba=float(tr.ba(tr.confusion(y0,guess.astype(float),p[adj]).sum(0))))
    diff=(target>1)!=y
    return dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_auxiliary_sha256=sha256(h).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=ref,
      n=len(t),source_verified=int(qualified.sum()),mismatches=int((diff&qualified).sum()),
      mismatch_auxiliary_cohort=int((diff&adj).sum()),auxiliary=b,
      official_on_same_aux_cohort=dict(parsed=sc(aux>1),majority=sc(majority>1)))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
