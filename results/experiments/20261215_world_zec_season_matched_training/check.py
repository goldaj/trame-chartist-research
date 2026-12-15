import contextlib,hashlib,io,json,runpy,sys
from pathlib import Path
import numpy as np
def main():
    src=Path(sys.argv[1])
    assert hashlib.sha256(src.read_bytes()).hexdigest()=="bd167f3e20d90152fa711956f2999de1a26e5a5026d981968959cbe64145bee9"
    original=sys.argv[:]
    try:
        sys.argv=[str(src),original[2]]
        with contextlib.redirect_stdout(io.StringIO()):
            q=runpy.run_path(str(src))
    finally: sys.argv=original
    T=q["T"];dates=T.astype("datetime64[s]").astype("datetime64[D]").astype(str)
    yy=np.array([int(d[:4]) for d in dates]);ss=np.array([d[5:] for d in dates])
    EV=yy==2021;y=q["Y"][EV];R=q["V"];A=q["A"]
    assert sum(EV)==365
    _,ii=np.unique(q["o"][EV]//(7*86400),return_inverse=True)
    rg=np.random.default_rng(20261215)
    G=[np.flatnonzero(ii==i) for i in np.unique(ii)]
    samples=[np.concatenate([G[j] for j in rr]) for rr in rg.integers(len(G),size=(1000,len(G)))]
    def ba(h,idx):
        a=h[idx];b=y[idx]
        return float((a[b].mean()+a[~b].mean())/2)
    allidx=np.arange(len(y))
    o={};dif={}
    for cohort,first in {"full":"01-01","no_opening_30":"04-20"}.items():
        S=set(ss[(yy==2019)&(ss>=first)])
        assert S<=set(ss[yy==2020])
        score={}
        for yr in (2019,2020):
            tr=(yy==yr)&np.isin(ss,sorted(S))
            assert int(sum(tr))==len(S) and max(T[tr])<min(T[EV])
            threshold=np.median(np.abs(R[tr]))
            F=np.array([q["word"](w)[0] for w in (np.sign(R).astype(int)*(1+(np.abs(R)>threshold))).tolist()])
            p=q["fit"](A,tr)[EV];w=q["fit"](np.c_[A,F],tr)[EV]
            h=(w>.5)==y;b=(p>.5)==y
            score[yr]=[ba(h,ii)-ba(b,ii) for ii in samples]
            o[f"{cohort}_{yr}"]=dict(n=len(S),cut=float(threshold),
              base=ba(b,allidx),strict=ba(h,allidx),repairs=int(sum(h&~b)),harms=int(sum(~h&b)),
              brier_base=float(np.mean((p-y)**2)),brier_strict=float(np.mean((w-y)**2)),
              ci_pp=(100*np.quantile(score[yr],[.025,.975])).tolist())
        dif[cohort]=(100*np.quantile(np.subtract(score[2019],score[2020]),[.025,.975])).tolist()
    assert o["full_2019"]["n"]==274 and (o["full_2019"]["repairs"],o["full_2019"]["harms"])==(5,0)
    print(json.dumps(dict(test_n=len(y),scores=o,diff_in_lifts_ci_pp=dif),indent=2))
if __name__=="__main__":main()
