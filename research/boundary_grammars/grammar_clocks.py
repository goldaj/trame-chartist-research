"""Causal clauses from a race between elapsed bars, traded volume and true range.

encode uses the order of input rows. Each row must be one completed candle. A
clause closes on the first bar by which two of the three clocks have reached
their budgets. All three restart on the next bar. Ties retain every clock that
crossed on the same bar. A candle is never split into inferred intrabar events.
"""
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

if __package__:
    from .state_hash import state_hash
else:
    from state_hash import state_hash


BUDGET = 8.0
CLAUSE_FIELDS = (
    "time_progress", "volume_progress", "range_progress",
    "first_bars", "first_volume", "first_range",
    "hit_bars", "hit_volume", "hit_range",
    "price_efficiency", "close_in_span", "scaled_move",
)


def _relative_activity(series):
    # The denominator is available at the previous close. A positive first
    # observation starts at unit rate. Zero/missing volume never rings a bell.
    typical = series.ewm(span=64, adjust=False, min_periods=1).mean().shift()
    rate = series.div(typical.where(typical > 0))
    return rate.fillna(series.gt(0).astype(float)).clip(0, 4).to_numpy()


def encode(df):
    """Close a clause once two distinct clocks reach the same budget."""
    return _encode(df, bars=None)


def encode_fixed(df, bars=6):
    """Periodic control with the very same clock readings and decoder inputs."""
    if not isinstance(bars, (int, np.integer)) or bars < 1:
        raise ValueError("bars must be a positive integer")
    return _encode(df, bars=bars)


def encode_delayed(df, lag=31):
    """Close current clauses on the original grammar's lagged boundary dates."""
    if isinstance(lag, bool) or not isinstance(lag, (int, np.integer)) or lag < 1:
        raise ValueError("lag must be a positive integer")
    natural = encode(df)["clause_end"].astype(bool)
    forced = natural.shift(lag, fill_value=False).to_numpy()
    return _encode(df, bars=None, forced=forced)


def _encode(df, bars, forced=None):
    close = pd.to_numeric(df["close"], errors="coerce").astype(float)
    if not np.all(np.isfinite(close) & (close > 0)):
        raise ValueError("encode requires finite positive closing prices")
    log_close = np.log(close)
    log_open = np.log(df["open"].where(df["open"] > 0)).fillna(log_close)
    prior = log_close.shift().fillna(log_open)
    high = np.maximum(np.log(df["high"].where(df["high"] > 0)).fillna(log_close), log_close)
    low = np.minimum(np.log(df["low"].where(df["low"] > 0)).fillna(log_close), log_close)
    true_range = np.maximum(high, prior) - np.minimum(low, prior)
    volume = pd.to_numeric(df["volume"], errors="coerce").replace([np.inf, -np.inf], np.nan)
    volume_rate = _relative_activity(volume.clip(lower=0))
    range_rate = _relative_activity(true_range)
    typical_range = true_range.ewm(span=64, adjust=False).mean().shift().fillna(true_range)

    high, low, price, start, scale = (v.to_numpy() for v in (high, low, log_close, prior, typical_range))
    move = price - start
    count = len(price)
    live = np.empty((count, len(CLAUSE_FIELDS)), dtype=float)
    ended = np.zeros(count, dtype=bool)
    previous_boundary = np.full(count, -1, dtype=int)
    previous_direction = np.zeros(count)
    last_end, last_move = -1, 0.0
    for i in range(count):
        if i == last_end + 1:
            age = volume_sum = range_sum = path = 0.0
            first = 0
            anchor = start[i]
            initial_scale = max(float(scale[i]), 1e-12)
            top = bottom = anchor
        age += 1
        volume_sum += volume_rate[i]
        range_sum += range_rate[i]
        path += abs(move[i])
        top, bottom = max(top, high[i]), min(bottom, low[i])
        time_hit = age >= BUDGET
        volume_hit = volume_sum >= BUDGET
        range_hit = range_sum >= BUDGET
        mask = int(time_hit) + 2 * int(volume_hit) + 4 * int(range_hit)
        if first == 0:
            first = mask
        displacement = price[i] - anchor
        live[i] = (
            min(age / BUDGET, 5), min(volume_sum / BUDGET, 5), min(range_sum / BUDGET, 5),
            bool(first & 1), bool(first & 2), bool(first & 4),
            time_hit, volume_hit, range_hit,
            displacement / max(path, 1e-12),
            (2 * price[i] - top - bottom) / max(top - bottom, 1e-12),
            np.clip(displacement / (initial_scale * np.sqrt(age)), -8, 8),
        )
        previous_direction[i] = np.sign(last_move)
        if forced is None:
            at_boundary = mask.bit_count() >= 2 if bars is None else age >= bars
        else:
            at_boundary = forced[i]
        if at_boundary:
            ended[i] = True
            last_end = i
            last_move = displacement
        previous_boundary[i] = last_end

    # On a closing bar the just-completed clause is already observable. Until
    # then the stored snapshot belongs to the most recent completed clause.
    completed = np.zeros_like(live)
    observed = previous_boundary >= 0
    completed[observed] = live[previous_boundary[observed]]
    features = np.column_stack([ended, observed, previous_direction, live, completed])
    names = ["clause_end", "has_completed", "prior_direction"]
    names += ["live_" + field for field in CLAUSE_FIELDS]
    names += ["completed_" + field for field in CLAUSE_FIELDS]
    return pd.DataFrame(features, columns=names, index=df.index)


def predict(x_train, y_train, x_test, *, state=None):
    """Gaussian-kernel ridge probability estimate with a fixed random Fourier basis."""
    x_train, x_test = np.asarray(x_train, dtype=float), np.asarray(x_test, dtype=float)
    y_train = np.asarray(y_train, dtype=float).reshape(-1)
    if len(y_train) == 0:
        raise ValueError("predict requires training observations")
    center = np.mean(x_train, axis=0)
    scale = np.maximum(x_train.std(axis=0), 1e-6)
    rng = np.random.default_rng(18731)
    width = 64
    weights = rng.normal(size=(len(center), width)) / np.sqrt(max(len(center), 1))
    bias = rng.uniform(0, 2 * np.pi, width)
    prior = (np.sum(y_train) + 1) / (len(y_train) + 2)
    if state is not None:
        # Closed-form ridge has no randomly initialized output coefficients.
        # The initial parameters are the actual random Fourier draw.
        state["initial_sha256"] = state_hash("fourier/initial", weights, bias)

    def map_rows(rows):
        normalized = np.clip((rows - center) / scale, -5, 5)
        return np.sqrt(2 / width) * np.cos(normalized @ weights + bias)

    # Centering gives an unpenalized intercept. One BLAS thread avoids overhead
    # on the small matrices and allows separate model fits to run concurrently.
    with threadpool_limits(limits=1, user_api="blas"):
        train_map = map_rows(x_train)
        mean_map = train_map.mean(axis=0)
        train_map -= mean_map
        gram = train_map.T @ train_map
        gram.flat[::width + 1] += 2 + 0.001 * len(y_train)
        coef = np.linalg.solve(gram, train_map.T @ (y_train - prior))
        if state is not None:
            state["fitted_sha256"] = state_hash(
                "fourier/fitted", weights, bias, center, scale, mean_map, prior, coef
            )
        return np.clip(prior + (map_rows(x_test) - mean_map) @ coef, 0.01, 0.99)
