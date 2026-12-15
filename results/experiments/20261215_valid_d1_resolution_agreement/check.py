from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="a2232bed3b1bc6dd75cc8bf473d25e08d3403384ad3c9df43153a165658b11bb"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='        scr={}'
assert s.count(needle)==1
s=s.replace(needle,'''        sf=P['fixed']>p;sw=P['rolled']>p;s0=q>p
        agree=(sf==sw)
        V=np.where(agree,.5*(P['fixed']+P['rolled']),q)
        assert np.all((V[agree]>p[agree])==sf[agree])
        P['consensus']=V
        W1=(sf!=s0)[m];W2=(sw!=s0)[m]
        def tab(v):return dict(n=int(v.sum()),repairs=int(sum(v&~B)),harms=int(sum(v&B)))
        Fd=((P['fixed'][m]>p[m])==yy);Wr=((P['rolled'][m]>p[m])==yy);C=((P['common'][m]>p[m])==yy)
        O=B|Wr|C;U=O|Fd
        def ba(a):return float((a[yy].mean()+a[~yy].mean())/2)
        audit=dict(shared=tab(W1&W2),fixed_only=tab(W1&~W2),rolled_only=tab(W2&~W1),union=tab(W1|W2),
                   agreements=int(sum(agree[m])),oracle0=ba(O),oracle1=ba(U),unique=int(sum(U&~O)))
        scr={}''')
s=s.replace('scores=scr)','scores=scr,audit=audit)')
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
