"""Frozen causal DR8 pilot. Only the pinned H1 pre-2022 reader sees market rows."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_btc.panel import read, files, START_MONITOR, END_MONITOR

H1 = 3600
SOURCE = "9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8"
PROTOCOL = "4daa36daa97c8c85b02a3b0a71efedd5a69efb83"


def cohort(ts, close, vol):
    v = np.r_[False, (np.diff(ts) == H1) & (vol[:-1] > 0) & (vol[1:] > 0)]
    i = np.arange(len(ts))
    since = i - np.maximum.accumulate(np.where(v, 0, i))
    ix = i[(since >= 20) & (ts + 2 * H1 < END_MONITOR)]
    target = np.minimum(ix + 1, len(ts) - 1)
    have = ts[target] == ts[ix] + H1
    return ix, target, have


def encode(x):
    limits = np.maximum(.25, np.median(np.abs(np.lib.stride_tricks.sliding_window_view(x, 8, axis=1)[:, :12]), axis=2))
    changes = x[:, 8:]
    last = np.max(np.where(np.abs(changes) >= limits, np.arange(12), -1), axis=1)
    age = 11 - last
    bucket = np.select([age == 0, age == 1, age <= 3], [0, 1, 2], default=3)
    side = (changes[np.arange(len(x)), np.maximum(last, 0)] > 0).astype(int)
    return np.where(last < 0, 8, 4 * side + bucket)


def probs(train, labels, score, fallback):
    n = np.bincount(train, minlength=9)
    p = (np.bincount(train, weights=labels, minlength=9) + 1) / (n + 2)
    p[8] = fallback
    return p[score], n


def month(t):
    return t.astype("datetime64[s]").astype("datetime64[M]")


def confusion(y, p, rate):
    yp = p > rate
    return np.stack([y & yp, y, ~y & ~yp, ~y], axis=1)


def ba(s):
    return .5 * (s[..., 0] / s[..., 1] + s[..., 2] / s[..., 3])


def check():
    x = np.zeros((5, 20))
    x[1, 19] = 4
    x[2, 18] = -4
    x[3, 17] = 4
    x[4, 12] = -4
    np.testing.assert_array_equal(encode(x), [8, 4, 1, 6, 3])
    t = np.arange(28) * H1
    c = np.arange(1., 29.)
    v = np.ones(28)
    a, _, _ = cohort(t, c, v)
    v[21] = 0
    b, k, have = cohort(t, c, v)
    assert a[0] == b[0] == 20 and k[0] == 21 and have[0] and v[k[0]] == 0
    assert a[-1] == len(t) - 1 and not cohort(t, c, np.ones(28))[2][-1]
    # Changing a future price/volume cannot change the prior eligibility or token.
    def tok(values):
        return encode((1e4 * np.diff(np.log(values[:21])))[None, :])
    before = tok(c)
    c[21:] *= 9
    np.testing.assert_array_equal(before, tok(c))


def run(folder, out):
    check()
    mainfile = files(folder, "H1")[0]
    assert sha256(mainfile.read_bytes()).hexdigest() == SOURCE
    ts, close, vol = read("H1", folder)
    ix, target, have = cohort(ts, close, vol)
    label_ts = ts[ix] + 2 * H1
    report = {}
    keep = []
    for split, mask in (("train", label_ts < START_MONITOR), ("monitor", label_ts >= START_MONITOR)):
        j, k = ix[mask & have], target[mask & have]
        ret = 1e4 * np.log(close[k] / close[j])
        x = 1e4 * np.diff(np.log(close[j[:, None] + np.arange(-20, 1)]), axis=1)
        keep.append((x, ret > 0, label_ts[mask & have], vol[k] > 0))
        report[split] = dict(planned=int(mask.sum()), observed=len(k), missing=int((mask & ~have).sum()),
                             zero_target_volume=int((vol[k] == 0).sum()), flats=int((ret == 0).sum()),
                             up=int((ret > 0).sum()))
    (x, y, tx, _), (z, yz, tz, hasvolume) = keep
    rate = float(y.mean())
    tr, mo = encode(x), encode(z)
    rotated = tr.copy()
    train_month = month(tx)
    for m in np.unique(train_month):
        ii = np.flatnonzero(train_month == m)
        rotated[ii] = np.roll(rotated[ii], len(ii) // 2)
    shock = lambda a: np.where(a == 8, 8, a // 4)
    mean, std = x.mean(axis=0), np.maximum(x.std(axis=0), 1)
    xs = np.column_stack((np.ones(len(x)), (x - mean) / std))
    zs = np.column_stack((np.ones(len(z)), (z - mean) / std))
    beta = np.linalg.solve(xs.T @ xs / len(y) + np.diag([0] + [.1] * 20), xs.T @ y / len(y))
    dr, counts = probs(tr, y, mo, rate)
    names = {
        "train_rate": np.full(len(z), rate),
        "current_sign": probs((x[:, -1] > 0).astype(int), y, (z[:, -1] > 0).astype(int), rate)[0],
        "shock_sign": probs(shock(tr), y, shock(mo), rate)[0],
        "ridge20": np.clip(zs @ beta, 0, 1),
        "dr8_rotated_train": probs(rotated, y, mo, rate)[0],
        "dr8": dr,
    }
    months, g = np.unique(month(tz), return_inverse=True)
    draws = np.random.default_rng(20261206).integers(len(months), size=(2000, len(months)))
    agg, bs = {}, {}
    for key, p in names.items():
        c = confusion(yz, p, rate)
        blocks = np.array([c[g == n].sum(axis=0) for n in range(len(months))])
        bs[key] = ba(blocks[draws].sum(axis=1))
        agg[key] = dict(ba=float(ba(c.sum(axis=0))), ci95=np.quantile(bs[key], [.025, .975]).tolist(),
                        brier=float(np.mean((p-yz)**2)), ba_target_volume_positive=float(ba(c[hasvolume].sum(axis=0))))
    pairs = bs["dr8"] - bs["current_sign"]
    out.mkdir(parents=True, exist_ok=True)
    predictions = dict(label_ts=tz, y=yz, **names)
    h = sha256()
    for k, v in predictions.items():
        h.update(k.encode())
        h.update(v.tobytes())
    np.savez_compressed(out / "private_predictions.npz", **predictions)
    report.update(protocol=PROTOCOL, source_sha256=SOURCE, months=len(months), train_prior=rate,
                  dr8_train_state_counts=counts.tolist(), scores=agg,
                  dr8_vs_current_sign_ci95=np.quantile(pairs, [.025, .975]).tolist(),
                  predictions_content_sha256=h.hexdigest(), implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  numpy=np.__version__)
    (out / "metrics.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--data", type=Path, default=Path("input"))
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--check-only", action="store_true")
    args = p.parse_args()
    if args.check_only:
        check()
        print("DR8 contract checks passed")
    else:
        run(args.data, args.out)
