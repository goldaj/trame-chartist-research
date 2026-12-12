from pathlib import Path
import numpy as np
import sys
def explain(label,y,ref,trial,prior,strict):
    pred=lambda z:z>prior if strict else z>=prior
    base=pred(ref); alt=pred(trial)
    stable=base==alt
    good=~stable&(alt==y);bad=~stable&(alt!=y)
    gain=(ref-y)**2-(trial-y)**2
    print(label,'base positive alt positive',base.mean(),alt.mean())
    print('recalls base/alt by class',[(float((base[y==z]==z).mean()),float((alt[y==z]==z).mean())) for z in (False,True)])
    for name,m in [('same',stable),('gain',good),('loss',bad),('any flip',~stable)]:
        print(name,int(m.sum()),'Brier contribution',gain[m].sum()/len(gain),'margin median',np.median(abs(ref[m]-prior[m])))
    assert abs(gain.mean()-sum(gain[m].sum()/len(gain) for m in (stable,good,bad)))<1e-14
def run(path,which):
    path=path.resolve();sys.path.insert(0,str(path.parent))
    raw=path.read_text()
    if which=='H1':
        marker='        ye=y[ev];base='
        pos=raw.index(marker)
        new='        if year==2018: explain("H1",y[ev],q[ev],d["ordered"][ev],pr[ev],False)\n'
    else:
        marker='    for name,p in '
        pos=raw.index(marker)
        new='    explain("D1",y[ev],q[ev],res[0,ev],pr[ev],True)\n'
    exec(compile(raw[:pos]+new+raw[pos:],str(path),'exec'),{'__name__':'__main__','explain':explain})
    sys.path.pop(0)
if __name__=='__main__':
    run(Path(sys.argv[1]),'H1');run(Path(sys.argv[2]),'D1')
