"""Finite causal synthetic worlds and chart representations. No network or data readers."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

WORLDS = ("iid", "shape", "event", "wick", "text", "innovation")
OFFSETS = (0, 1, 3, 7)
WIDTHS = (3, 6, 9, 12, 18, 24, 36, 72)
TEXT = {-1: "Impulsion baissière annoncée", 1: "Impulsion haussière annoncée"}
TEXT_VALUE = {value: key for key, value in TEXT.items()}


@dataclass(frozen=True)
class Notice:
    published: int
    arrived: int
    text: str


@dataclass(frozen=True)
class Series:
    r: np.ndarray
    hi: np.ndarray  # excursions relative to the prior close, in bps
    lo: np.ndarray
    volume: np.ndarray
    notices: tuple[Notice, ...]


def bulletin(rows: tuple[Notice, ...], t: int) -> tuple[float, ...]:
    """Only use notices visible at the origin: avoid leaking missing-document counts."""
    seen = [x for x in rows if 0 <= t - max(x.published, x.arrived) <= 16]
    if not seen:
        return (0., 0., 0., -1., -1.)
    last = max(seen, key=lambda x: (max(x.published, x.arrived), x.published))
    return (float(TEXT_VALUE.get(last.text, 0)), 1., float(len(seen)),
            float(t - max(last.published, last.arrived)), float(last.arrived - last.published))


def paths(r: np.ndarray) -> np.ndarray:
    return np.r_[0., np.cumsum(r)]


def events(r: np.ndarray, threshold: float = 20.) -> tuple[int, int, float, int]:
    """Replayed in the finite past window; emissions at confirmation, never at extrema."""
    direction, last, peak, trough, total, count = 0, 0, 0., 0., 0., 0
    for i, inc in enumerate(r, 1):
        total += inc
        if not direction:
            if abs(total) >= threshold:
                direction = 1 if total >= threshold else -1
                last, peak, trough, count = i, total, total, count + 1
        elif direction > 0:
            peak = max(peak, total)
            if peak - total >= threshold:
                direction, last, trough, count = -1, i, total, count + 1
        else:
            trough = min(trough, total)
            if total - trough >= threshold:
                direction, last, peak, count = 1, i, total, count + 1
    distance = peak - total if direction > 0 else total - trough if direction < 0 else abs(total)
    return direction, len(r) - last, float(distance), count


def episode(rng: np.random.Generator, world: str, length: int = 360) -> Series:
    if world not in WORLDS:
        raise ValueError(f"unknown world: {world}")
    r = np.zeros(length)
    hi, lo, volume = (np.zeros(length) for _ in range(3))
    notices = tuple(
        Notice(t, t + int(rng.integers(0, 7)), TEXT[int(rng.choice((-1, 1)))])
        for t in range(length) if rng.random() < .22
    )
    for t in range(length):
        mu = 0.
        if world == "shape" and t >= 32:
            fast = 1 if r[t-6:t].sum() > 0 else -1
            old = 1 if r[t-32:t-8].sum() > 0 else -1
            mu = 6. * fast * old
        elif world == "event" and t >= 72:
            sign, age, distance, _ = events(r[t-72:t])
            mu = sign * (5. if age < 4 else -4. if distance >= 8. else 0.)
        elif world == "wick" and t:
            upper = hi[t-1] - max(0., r[t-1])
            lower = min(0., r[t-1]) - lo[t-1]
            mu = 6. * (1 if lower > upper else -1)
        elif world == "text" and t:
            mark, _, _, age, _ = bulletin(notices, t-1)
            mu = 7. * mark if age >= 0 else 0.
        elif world == "innovation" and t >= 8:
            vol_state = 1 if np.abs(r[t-8:t-2]).mean() > 5. else -1
            mu = .2 * r[t-1] + 5. * vol_state * (1 if r[t-2] > 0 else -1)
        r[t] = mu + rng.normal(0., 5.)
        hi[t] = max(r[t], 0.) + rng.exponential(2.5)
        lo[t] = min(r[t], 0.) - rng.exponential(2.5)
        volume[t] = rng.gamma(3., 1.) + .3 * abs(r[t])
    return Series(r, hi, lo, volume, notices)


def context_group(r: np.ndarray) -> np.ndarray:
    p, sd = paths(r), float(np.std(r))
    prev = r[:-1]
    eps = 1e-8
    half = len(r)//2
    step_sign = np.sign(r)
    return np.array((
        p[-1], np.mean(np.abs(r)), sd, np.ptp(p),
        r[-1], p.max(), p.min(), p[-1]-p.max(),
        p[-1]-p.min(), p[-1]/(np.abs(r).sum()+eps), np.mean(r>0), r[half:].sum()-r[:half].sum(),
        len(r)-int(np.argmax(p)), len(r)-int(np.argmin(p)), np.max(r), np.min(r),
        np.median(r), np.quantile(r,.75)-np.quantile(r,.25), np.mean(step_sign[1:]!=step_sign[:-1]),
        np.mean(prev*r[1:]), np.mean(np.maximum(r,0)), np.mean(np.maximum(-r,0)),
        (p[-1]-p.min())/(np.ptp(p)+eps), np.dot(r, np.arange(len(r))-(len(r)-1)/2),
    ), dtype=float)


def f1(r: np.ndarray) -> np.ndarray:
    scale = max(1., float(np.median(np.abs(r[:-1]))))
    v = r[-8:]/scale
    edges = np.array((0., .5, 1., 2., 4.))
    ids = np.minimum(np.searchsorted(edges[1:], np.abs(v), "right"), len(edges)-1)
    return np.r_[np.sign(v), ids, np.clip(np.abs(v)-edges[ids], 0, 4), scale]


def p1(r: np.ndarray) -> np.ndarray:
    blocks = (r[-32:-16], r[-16:], r[-8:-4], r[-4:])
    out = []
    for block in blocks:
        p = paths(block)
        h = len(block)//2
        out.extend((p[-1], p.min(), p.max(), block[h:].sum()-block[:h].sum()))
    return np.asarray(out)


def relation(r: np.ndarray) -> tuple[np.ndarray, tuple[str, str, str]]:
    # Reference is prior to the crossing/return/confirmation window; no retroactive marks.
    p = paths(r)
    low, high = min(p[-28:-4]), max(p[-28:-4])
    d_hi, d_lo = p[-1]-high, p[-1]-low
    above = p[-4:] > high
    below = p[-4:] < low
    flag = "au-dessus" if above[-1] else "au-dessous" if below[-1] else "dans"
    cross = "neuf" if above[-1] and not above[-2] or below[-1] and not below[-2] else "non"
    retest = "retour" if (above[:-1].any() and not above[-1] or
                          below[:-1].any() and not below[-1]) else "absent"
    return np.array((d_hi, d_lo, high-low)), (flag, cross, retest)


CATEGORIES = (("au-dessus", "au-dessous", "dans"), ("neuf", "non"), ("retour", "absent"))


def structured_language(cats: tuple[str, ...]) -> np.ndarray:
    # Render and parse an intentionally closed vocabulary; identical facts to category baseline.
    message = "Zone : " + cats[0] + " ; signal : " + cats[1] + " ; réintégration : " + cats[2]
    fields = tuple(s.split(" : ", 1)[1] for s in message.split(" ; "))
    return np.array([float(v == x) for v, options in zip(fields, CATEGORIES, strict=True)
                     for x in options])


def hier1(r: np.ndarray, t: int) -> np.ndarray:
    # Fixed clock alignment, only completed blocks ending on or before t.
    out = list(r[-4:])
    for w in (2, 4, 8, 16, 32):
        age = (t + 1) % w
        block = r[len(r)-age-w:len(r)-age]
        out.extend((block.sum(), block[w//2:].sum()-block[:w//2].sum(), age))
    return np.asarray(out)


def core_token(series: Series, t: int) -> dict[str, np.ndarray]:
    if not 71 <= t < len(series.r):
        raise ValueError("unavailable token origin")
    r = series.r[t-71:t+1]
    desc = np.stack([context_group(r[-w:]) for w in WIDTHS], axis=1).ravel()
    rel, cats = relation(r)
    ordered = np.asarray([CATEGORIES[i].index(x) for i,x in enumerate(cats)])
    dir_, age, dist, count = events(r)
    u = series.hi[t-11:t+1]
    d = series.lo[t-11:t+1]
    recent = r[-12:]
    v = series.volume[t-11:t+1]
    body_hi = u - np.maximum(0.,recent)
    body_lo = np.minimum(0.,recent) - d
    bars = np.stack((recent,u,d,v),axis=1)
    chart = np.stack((recent,body_hi,body_lo,u-d,(recent-d)/(u-d+1e-8),v),axis=1)
    exo = bulletin(series.notices,t)
    volscale = max(float(np.std(r[:-1])),1.)
    return {
        "F1": f1(r), "P1": p1(r), "E1": np.array((dir_,age,dist,count,r[-1])),
        "REL1": np.r_[rel, ordered], "HIER1": hier1(r,t), "V1_PATCH": r[-16:],
        "CX1": desc, "L1a_CATS": ordered,
        "L1a": structured_language(cats), "L1b_WORD": np.array(exo),
        "L1b_META": np.array(exo[1:]),
        "B1_RAW": bars.ravel(), "B1": chart.ravel(),
        "I1_BASE": np.array((.2*r[-1],volscale)),
        "I1": np.r_[r[-16:]-.2*r[-17:-1],.2*r[-1],volscale],
    }


def encode(series: Series, origins: np.ndarray) -> dict[str,np.ndarray]:
    # Reuse precomputed origin tokens across overlapping windows; no use of r[t+1].
    cache: dict[int,dict[str,np.ndarray]] = {}
    out = {}
    for orig in origins:
        t = int(orig)
        if not 78 <= t < len(series.r):
            raise ValueError("history unavailable")
        src = []
        for offset in OFFSETS:
            j=t-offset
            if j not in cache:
                cache[j]=core_token(series,j)
            src.append(cache[j])
        for key in src[0]:
            out.setdefault(key,[]).append(np.concatenate([row[key] for row in src]))
        out.setdefault("RAW79",[]).append(series.r[t-78:t+1])
        out.setdefault("RAW16",[]).append(np.concatenate([row["V1_PATCH"] for row in src]))
        out.setdefault("LAG12",[]).append(series.r[t-11:t+1])
    return {key:np.asarray(values) for key,values in out.items()}
