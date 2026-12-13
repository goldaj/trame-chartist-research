import hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]).read_text()
assert hashlib.sha256((src.rstrip()+"\n").encode()).hexdigest()=="c98914895d57ca183ece2b786d674c24b8c275e693b9f60b76e199160ad4bdaf"
old='        f=changed[mon];repair=(f==yy)&(bb!=yy);harm=(f!=yy)&(bb==yy)'
new='''        if i==0:
            Common=changed.copy()
            common_margin=margin.copy()
            common_margin[idx]+=U@beta
        f=changed[mon];repair=(f==yy)&(bb!=yy);harm=(f!=yy)&(bb==yy)'''
assert src.count(old)==1
src=src.replace(old,new)
old='    return s\nif __name__=="__main__":'
new='''    assert [(a["repair"],a["harm"]) for a in s["arms"].values()]==[(303,338),(290,341),(293,340)]
    cc=Common[mon]
    assert np.array_equal(Common[idx[test]],common_margin[idx[test]]>0)
    s["local"]={}
    weights=.5/np.bincount(yy.astype(int))[yy.astype(int)]
    for j,key in enumerate(("silent_beat","reversed")):
        x0=idx[train & (v[:,j]>0)]
        j0=idx[test & (v[:,j]>0)]
        k0=np.isin(np.flatnonzero(mon),j0)
        theta=0.
        for _ in range(24):
            pp=1/(1+np.exp(-np.clip(common_margin[x0]+theta,-40,40)))
            theta-=float(((pp-y[x0]).sum()+20*theta)/((pp*(1-pp)).sum()+20))
        final=Common.copy()
        final[j0]=common_margin[j0]+theta>0
        ff=final[mon]
        assert np.array_equal(ff[~k0],cc[~k0])
        repair=(ff==yy)&(cc!=yy);harm=(ff!=yy)&(cc==yy)
        d=repair.astype(int)-harm.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (d*~yy,d*yy,~yy,yy)],axis=1)[draws].sum(axis=1)
        s["local"][key]=dict(delta_logit=theta,ba=ba(ff,yy),repair=int(repair.sum()),harm=int(harm.sum()),ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist(),n=int(k0.sum()),cut_errors=int(sum(k0&(bb!=yy))),common_errors=int(sum(k0&(cc!=yy))),cut_ceiling=ba(bb,yy)+float(weights[k0&(bb!=yy)].sum()),common_ceiling=ba(cc,yy)+float(weights[k0&(cc!=yy)].sum()))
    return s
if __name__=="__main__":'''
assert src.count(old)==1
src=src.replace(old,new)
sys.argv=sys.argv[1:]
exec(compile(src,"attribution_replay.py","exec"),dict(__name__="__main__"))
