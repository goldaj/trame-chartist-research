from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="7f2c5bf84396ae07c107b82c4ad97419112391358dbdbf5ac8caafd7d0b91add"
s=src.read_text()
a=s.index("s=s.replace(\"w=q");b=s.index("s=s.replace(\"changed_graph",a)
s=s[:a]+'''s=s.replace("w=q.copy();w[E]=tr.fit(u,q,y,T,E);P[name]=w",\'''w=q.copy();w[E]=tr.fit(u,q,y,T,E);P['ridge_'+name]=w
            tree=KDTree(u[T],leaf_size=40,metric='euclidean')
            h,I=tree.query(u[E],k=64,return_distance=True)
            out=q.copy();out[E]=np.clip(q[E]+0.5*((y[T]-q[T])[I].mean(1)),0,1);P['near_'+name]=out
            days=o[T]//86400
            d1=[len(np.unique(days[i])) for i in I]
            u0=u[E];selected=np.zeros_like(I);hd=np.zeros(len(u0));fall=0
            for i0 in range(0,len(u0),512):
                j0=min(len(u0),i0+512)
                h0,i0m=tree.query(u0[i0:j0],k=256,return_distance=True)
                def keep(x):
                    return np.sort(np.unique(days[x],return_index=True)[1])[:64]
                J=[keep(x) for x in i0m]
                bad=np.flatnonzero([len(j)<64 for j in J])
                fall+=len(bad)
                if len(bad):
                    hb,ib=tree.query(u0[i0+bad],k=64*24,return_distance=True)
                    for w,ibad in enumerate(bad):
                        k=keep(ib[w]);assert len(k)==64
                        selected[i0+ibad]=ib[w,k];hd[i0+ibad]=hb[w,k[-1]]
                for qj,j in enumerate(J):
                    if len(j)==64:
                        selected[i0+qj]=i0m[qj,j];hd[i0+qj]=h0[qj,j[-1]]
            assert min(len(np.unique(days[j])) for j in selected)==64
            assert np.all(hd>=h[:,-1]-1e-10)
            out=q.copy();out[E]=np.clip(q[E]+0.5*((y[T]-q[T])[selected].mean(1)),0,1);P['day_'+name]=out
            META.setdefault(str(yr),{})[name]=dict(distinct_median=float(np.median(d1)),
                under32=int(sum(np.array(d1)<32)),n=len(d1),fallback=int(fall),
                median_original64=float(np.median(h[:,-1])),median_distinct64=float(np.median(hd)),
                median_extra_distance=float(np.median(hd-h[:,-1])))\''')
s=s.replace("different_common=int(sum(h!=M['common'])),", "different_common=int(sum(h!=M[(name.split('_',1)[0] if '_' in name else 'ridge')+'_common'])),")
s=s.replace("ci_reflection=ci(h,M['reflection']),ci_common=ci(h,M['common'])",
            "ci_pure_hours=ci(h,M['near_'+name.split('_',1)[-1]] if '_' in name else M['CUT'])")
'''+s[b:]
s=s.replace("exec(compile(s,str(src),'exec'))","s=s.replace('results=R)','results=R,neighbors=META)').replace('if __name__==','META={}\\nif __name__==')\nexec(compile(s,str(src),'exec'))")
exec(compile(s,str(src),'exec'))
