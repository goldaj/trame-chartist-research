"""Extend audited BTCUSDT spot/USD-M H1 flow panel, pre-2022 only."""
from research.trame_parallel.world_perp_spot_taker_divergence import fetch,load,BASE,URLError,json,sys,np,Path,sha256
from concurrent.futures import ThreadPoolExecutor
MONTHS=[f"{y}-{m:02d}" for y in (2020,2021) for m in range(1,13)]
def run(spot,perp,do_fetch):
    perp.mkdir(exist_ok=True)
    stats={}
    def download(mo):
        path=perp/f"BTCUSDT-1h-{mo}.zip"; tag=path.with_suffix(".zip.CHECKSUM")
        if do_fetch and not(path.exists() and tag.exists()):
            try:
                raw,sign=fetch(BASE+path.name,120000),fetch(BASE+tag.name,2000)
                assert sha256(raw).hexdigest()==sign.decode().split()[0]
                path.write_bytes(raw);tag.write_bytes(sign)
            except URLError as e:return (mo,{"source_unavailable":True})
        if not(path.exists() and tag.exists()):return (mo,{"source_unavailable":True})
        return (mo,None)
    with ThreadPoolExecutor(max_workers=4 if do_fetch else 1) as pool:
        status=list(pool.map(download,MONTHS))
    for mo,error in status:
        if error:stats[mo]=error;continue
        a,A=load(spot,mo);b,B=load(perp,mo)
        T=sorted(set(A)&set(B));x=np.array([A[u] for u in T]);y=np.array([B[u] for u in T])
        g=lambda v:(v>.05).astype(int)-(v<-.05).astype(int)
        q,r=g(x),g(y)
        stats[mo]=dict(spot=a,perpetual=b,matched=len(T),symbol_diff=int((q!=r).sum()),opposite=int((q*r<0).sum()))
    summary={year:{k:sum(z.get(k,0) for m,z in stats.items() if m.startswith(year)) for k in ("matched","symbol_diff","opposite")} for year in ("2020","2021")}
    return dict(by_month=stats,by_year=summary)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2]),"--fetch" in sys.argv),sort_keys=True,indent=2))
