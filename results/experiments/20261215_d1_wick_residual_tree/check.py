from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="ff1f36ac79cc76aad157ab14b80f676c7d1486110187d4c2aece5d0e876852d9"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w'
assert s.count(needle)==1
s='from sklearn.tree import DecisionTreeRegressor\\nimport sklearn\\n'+s
s=s.replace('        P={"TWIN":q.copy()}','        P={"TWIN":q.copy()}; leaves={}')
s=s.replace(needle,needle+'''
            for d in (2,4):
                tree=DecisionTreeRegressor(max_depth=d,min_samples_leaf=64,random_state=20261215)
                tree.fit(z[train],y[train]-q[train])
                w=q.copy();w[ev]=np.clip(q[ev]+.5*tree.predict(z[ev]),0,1)
                P[name+str(d)]=w;leaves[name+str(d)]=int(tree.get_n_leaves())
''')
s=s.replace("altered_coupling=int(","leaves=leaves,altered_coupling=int(")
s=s.replace("ci_common=ci(h,H['common'])","ci_common=ci(h,H['common']),ci_same_decoder_rolled=ci(h,H['rolled'+k[-1]]) if k[-1] in '24' else None,ci_same_decoder_common=ci(h,H['common'+k[-1]]) if k[-1] in '24' else None")
s=s.replace('source_pin=PIN,baseline_pin=REF,results=R','source_pin=PIN,baseline_pin=REF,sklearn=sklearn.__version__,results=R')
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
