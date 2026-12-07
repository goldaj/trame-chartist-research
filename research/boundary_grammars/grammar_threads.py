"""Reentrant price-zone threads and a supervised diffusion decoder.

Each log-price band maintains its own sequence of letters across departures
and revisits. States are updated only after observing a completed bar and
only the row at that time is emitted. The four-thread clock parser is a
control for periodic reassignment with the same state update and decoder.
"""
import math

import numpy as np
import pandas as pd
from scipy import sparse

if __package__:
    from .state_hash import state_hash
else:
    from state_hash import state_hash


_BAND_WIDTH = math.log1p(0.008)
_QUIET_WIDTH = math.log1p(0.0008)
_GRAPH_COLUMNS = (
    "time_since_local_bar", "last_exit_side", "current_step",
    "local_step", "previous_visits",
)
_DIMS = (5, 3, 3, 3, 3)
_COLUMNS = _GRAPH_COLUMNS + ("previous_local_step", "visit_length_bin", "is_return")
_NODES = math.prod(_DIMS)
_PRIOR_WEIGHT = 8
_NEIGHBOR_WEIGHT = 24
_ITERATIONS = 64


def _letter(change):
    if change > _QUIET_WIDTH:
        return 2
    return int(change >= -_QUIET_WIDTH)


def _age(gap):
    if gap == 1:
        return 1
    if gap <= 6:
        return 2
    return 3 if gap <= 24 else 4


class _Thread:
    __slots__ = ("index", "price", "exit_side", "visits", "step")

    def __init__(self, index, price):
        self.index = index
        self.price = price
        self.exit_side = 1
        self.visits = 0
        self.step = 1


def _parse(df, bars=None, lag=0):
    close = df["close"].to_numpy(dtype=float)
    if np.any(~np.isfinite(close)) or np.any(close <= 0):
        raise ValueError("zone threads require finite, positive close prices")
    prices = np.log(close)
    out = np.empty((len(prices), len(_COLUMNS)), dtype=np.int8)
    if bars is None:
        ids = np.floor(prices / _BAND_WIDTH).astype(np.int64)
        if lag:
            ids = ids[np.maximum(np.arange(len(ids)) - lag, 0)]
    else:
        ids = (np.arange(len(prices)) // bars) % 4
    threads = {}
    last_id = None
    visit_length = 0
    for i, (price, area) in enumerate(zip(prices, ids)):
        switched = area != last_id
        change = price - prices[i - 1] if i else 0.0
        if switched:
            if last_id is not None:
                threads[last_id].exit_side = int(np.sign(change)) + 1
            visit_length = 0
        visit_length += 1
        thread = threads.get(area)
        if thread is None:
            thread = _Thread(i, price)
            threads[area] = thread
            age = 0
            local_step = 1
        else:
            age = _age(i - thread.index)
            local_step = _letter(price - thread.price)

        if switched:
            thread.visits += 1
        # "previous_visits" counts earlier entries, excluding the current stay.
        out[i] = (
            age, thread.exit_side, _letter(change), local_step, min(2, thread.visits - 1),
            thread.step, min(6, visit_length), int(switched and age > 0),
        )
        thread.index = i
        thread.price = price
        thread.step = local_step
        last_id = area
    return pd.DataFrame(out, index=df.index, columns=_COLUMNS)


def encode(df):
    """Resume the same thread whenever the close returns to its fixed price band."""
    return _parse(df)


def encode_fixed(df, bars=6):
    """Use four interleaved threads, visiting each for a fixed number of bars."""
    if not isinstance(bars, (int, np.integer)) or bars < 1:
        raise ValueError("bars must be a positive integer")
    return _parse(df, bars)


def encode_delayed(df, lag=31):
    """Update the thread identified lag bars ago with the current observed close."""
    if not isinstance(lag, (int, np.integer)) or lag < 0:
        raise ValueError("lag must be a non-negative integer")
    return _parse(df, lag=lag)


def _neighbors():
    # Two nodes share an edge when one ordinal coordinate differs by one.
    # The unseen-age level is adjacent to both 'immediate' and 'long absent'.
    grid = np.arange(_NODES).reshape(_DIMS)
    origins, targets = [], []
    for axis, size in enumerate(_DIMS):
        a = grid.take(range(size - 1), axis=axis).ravel()
        b = grid.take(range(1, size), axis=axis).ravel()
        origins.extend((a, b))
        targets.extend((b, a))
    origins.extend((grid[0].ravel(), grid[-1].ravel()))
    targets.extend((grid[-1].ravel(), grid[0].ravel()))
    src, dst = np.concatenate(origins), np.concatenate(targets)
    weights = 1.0 / np.bincount(src, minlength=_NODES)[src]
    return sparse.csr_matrix((weights, (src, dst)), shape=(_NODES, _NODES))


_NEIGHBORS = _neighbors()


def _nodes(x):
    data = np.asarray(x)
    if data.ndim != 2 or data.shape[1] != len(_COLUMNS):
        raise ValueError("expected unscaled columns in the order returned by encode")
    return np.ravel_multi_index(data[:, :len(_DIMS)].astype(np.int64).T, _DIMS)


def _decoder_hash(prior, wins, counts, rates):
    return state_hash(
        "zone-threads/diffusion/v1", _DIMS, _PRIOR_WEIGHT, _NEIGHBOR_WEIGHT, _ITERATIONS,
        _NEIGHBORS.indptr, _NEIGHBORS.indices, _NEIGHBORS.data, prior, wins, counts, rates,
    )


def predict(x_train, y_train, x_test, *, state=None):
    """Solve a smoothed Bernoulli rate on the state graph using training labels."""
    train, test = _nodes(x_train), _nodes(x_test)
    labels = np.asarray(y_train, dtype=float).ravel()
    if len(labels) != len(train):
        raise ValueError("expected one label per training row")
    if state is not None:
        state["initial_sha256"] = _decoder_hash(
            0.5, np.zeros(_NODES), np.zeros(_NODES, dtype=np.int64), np.full(_NODES, 0.5),
        )
    if not len(labels):
        if state is not None:
            state["fitted_sha256"] = state["initial_sha256"]
        return np.full(len(test), 0.5)
    prior = (labels.sum() + 1) / (len(labels) + 2)
    wins = np.bincount(train, weights=labels, minlength=_NODES)
    counts = np.bincount(train, minlength=_NODES)
    rates = np.full(_NODES, prior)
    # Each node borrows 24 observations from its neighbours, and eight from
    # the global prior. The iteration is a contraction (factor at most 0.75).
    denominator = counts + (_PRIOR_WEIGHT + _NEIGHBOR_WEIGHT)
    for _ in range(_ITERATIONS):
        rates = (wins + _PRIOR_WEIGHT * prior + _NEIGHBOR_WEIGHT * (_NEIGHBORS @ rates)) / denominator
    if state is not None:
        state["fitted_sha256"] = _decoder_hash(prior, wins, counts, rates)
    return rates[test]
