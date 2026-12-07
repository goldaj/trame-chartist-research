"""BTC candle grammar using causal piecewise-linear corridors and random ferns.

Timestamps denote closed bars. A segment is a maximal prefix for which at least
one straight line through its anchor intersects every bar's log-close interval.
A token is emitted at the first incompatible observation. No endpoint or token
is backdated in the returned table. Parameters are fixed for both horizons.
"""

import numpy as np
import pandas as pd

if __package__:
    from .state_hash import StateHash
else:
    from state_hash import StateHash


_FIELDS = (
    "break_side", "log_age", "slope", "efficiency", "feasible_width",
    "position", "previous_log_age", "previous_slope", "previous_efficiency",
    "previous_break_side",
)


def _corridor(prices, scales, multiplier, period=None, forced=None):
    out = np.full((len(prices), len(_FIELDS)), np.nan)
    anchor = None
    path = 0.0
    lower, upper = -np.inf, np.inf
    previous = (0.0, 0.0, 0.0, 0.0)

    for t, (price, scale) in enumerate(zip(prices, scales)):
        if not (np.isfinite(price) and np.isfinite(scale) and scale > 0):
            anchor = None
            continue
        if anchor is None:
            anchor = t
            path = 0.0
            lower, upper = -np.inf, np.inf
            previous = (0.0, 0.0, 0.0, 0.0)
            out[t] = 0.0
            continue

        age = t - anchor
        change = price - prices[anchor]
        radius = multiplier * scale
        new_lower, new_upper = (change - radius) / age, (change + radius) / age
        if period is None and forced is None:
            side = int(new_lower > upper) - int(new_upper < lower)
            start_new = side != 0
        else:
            # A freshly initialized corridor has no finished interval yet.
            start_new = age > period if forced is None else (forced[t] and age > 1)
            # On a clock break, use the chord's side relative to the previous
            # interval centre. A perfect continuation emits a neutral break.
            side = int(np.sign(change / age - 0.5 * (lower + upper))) if start_new else 0
        if start_new:
            # At bar t preserve the previous segment's geometry; the last
            # close is the anchor for the newly observed segment.
            old_age = age - 1
            old_change = prices[t - 1] - prices[anchor]
            previous = (
                np.log1p(old_age),
                old_change / (old_age * scales[anchor]),
                old_change / path if path else 0.0,
                float(side),
            )
            anchor = t - 1
            age = 1
            change = price - prices[anchor]
            lower, upper = change - radius, change + radius
            path = 0.0
        else:
            lower, upper = max(lower, new_lower), min(upper, new_upper)

        path += abs(price - prices[t - 1])
        slope = change / age
        # The clock may retain an inconsistent segment. It then has zero
        # feasible width. The midpoint minimizes worst slope-constraint error.
        width = max(0.0, upper - lower)
        midpoint = (lower + upper) * 0.5
        out[t] = (
            side, np.log1p(age), slope / scales[anchor],
            change / path if path else 0.0, width * age / (2.0 * radius),
            (slope - midpoint) * age / radius, *previous,
        )
    return out


def _encode(df, fine_period, coarse_period, forced=(None, None)):
    logs = {
        col: np.log(df[col].astype(float).where(df[col].astype(float) > 0))
        for col in ("high", "low", "close")
    }
    previous_close = logs["close"].shift(1)
    true_range = pd.concat(
        [logs["high"] - logs["low"], (logs["high"] - previous_close).abs(),
         (logs["low"] - previous_close).abs()], axis=1
    ).max(axis=1)
    # Ignore scale at the current bar so a large jump cannot widen its own door.
    scale = true_range.ewm(span=32, adjust=False).mean().shift(1).clip(lower=1e-8)
    prices, scales = logs["close"].to_numpy(), scale.to_numpy()
    fine = _corridor(prices, scales, 0.6, fine_period, forced[0])
    coarse = _corridor(prices, scales, 1.8, coarse_period, forced[1])
    cols = [f"{level}_{field}" for level in ("fine", "coarse") for field in _FIELDS]
    result = pd.DataFrame(np.column_stack((fine, coarse)), columns=cols, index=df.index)
    result["slope_alignment"] = np.sign(fine[:, 2]) * np.sign(coarse[:, 2])
    result["relative_log_age"] = fine[:, 1] - coarse[:, 1]
    return result


def encode(df):
    """Return causal numeric representations at the original decisions/index."""
    return _encode(df, None, None)


def encode_fixed(df, bars=6):
    """Control: reset after fixed spans of bars and 3*bars returns.

    Uses identical interval geometry, morphology, column order and decoder.
    Fixed-clock infeasibility sets width to zero. Phase and signed break then
    refer to the midpoint of the two tightest bounds.
    """
    if isinstance(bars, bool) or not isinstance(bars, (int, np.integer)) or bars < 1:
        raise ValueError("bars must be a positive integer")
    return _encode(df, bars, 3 * bars)


def encode_delayed(df, lag=31):
    """Replay each scale's natural break dates after lag bars on current prices."""
    if isinstance(lag, bool) or not isinstance(lag, (int, np.integer)) or lag < 1:
        raise ValueError("lag must be a positive integer")
    natural = encode(df)
    schedules = tuple(
        natural[level + "_break_side"].fillna(0).ne(0).shift(lag, fill_value=False).to_numpy()
        for level in ("fine", "coarse")
    )
    return _encode(df, None, None, schedules)


def predict(x_train, y_train, x_test, *, state=None):
    """Bag fixed-seed random ferns with hierarchical empirical-Bayes smoothing.

    In each fern, all cells at one depth share the same binary question.
    A cell borrows 24 pseudo-observations from its parent's estimate. Ferns
    are fit on the supplied training fold and output fixed probabilities.
    """
    x_train, x_test = np.asarray(x_train, dtype=float), np.asarray(x_test, dtype=float)
    y = np.asarray(y_train, dtype=float).reshape(-1)
    if not len(y):
        raise ValueError("At least one training observation is required")
    # The initialized state is the realized, label-free ensemble of split
    # questions and a Beta(1,1) root. Fitted hashes additionally cover every
    # supervised cell count and posterior; neither digest uses test rows.
    if state is not None:
        initial = StateHash("ferns/initial", "root_pseudocounts", [1, 1])
        fitted = StateHash("ferns/fitted")
    prior = (y.sum() + 1.0) / (len(y) + 2.0)
    thresholds = np.quantile(x_train, [0.15, 0.30, 0.5, 0.7, 0.85], axis=0)
    maxima = np.max(x_train, axis=0)
    valid = []
    for column in range(x_train.shape[1]):
        # The maximum cannot split a node under a strict greater-than rule.
        cuts = np.unique(thresholds[:, column])
        cuts = cuts[cuts < maxima[column]]
        if cuts.size:
            valid.append((column, cuts))
    if state is not None:
        fitted.add("root", prior, len(y), y.sum(), "quantiles", thresholds, maxima)
    if not valid:
        if state is not None:
            state.update(initial_sha256=initial.hexdigest(), fitted_sha256=fitted.hexdigest())
        return np.full(len(x_test), prior)
    rng = np.random.default_rng(27943)
    prediction = np.zeros(len(x_test))
    depth = min(6, len(valid))
    for fern in range(48):
        train_cell = np.zeros(len(y), dtype=np.int32)
        test_cell = np.zeros(len(x_test), dtype=np.int32)
        posterior = np.array([prior])
        if state is not None:
            initial.add("fern", fern)
            fitted.add("fern", fern)
        for idx in rng.choice(len(valid), size=depth, replace=False):
            column, cuts = valid[idx]
            threshold = rng.choice(cuts)
            train_cell = train_cell * 2 + (x_train[:, column] > threshold)
            test_cell = test_cell * 2 + (x_test[:, column] > threshold)
            parent = posterior.repeat(2)
            counts = np.bincount(train_cell, minlength=len(parent))
            positive = np.bincount(train_cell, weights=y, minlength=len(parent))
            posterior = (positive + 24.0 * parent) / (counts + 24.0)
            if state is not None:
                initial.add(column, threshold)
                fitted.add(column, threshold, counts, positive, posterior)
        prediction += posterior[test_cell]
    if state is not None:
        state.update(initial_sha256=initial.hexdigest(), fitted_sha256=fitted.hexdigest())
    return prediction / 48.0
