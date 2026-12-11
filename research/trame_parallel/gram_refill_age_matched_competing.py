"""Fixture GRAM, no market data. t is a known receive timestamp in seconds."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Event:
    t: int
    px: int
    qty: int

def outcome(events, cutoff):
    past = [e for e in events if e.t <= cutoff]
    assert len(past) >= 2
    base, trigger = past[:2]
    assert base.px == trigger.px and 2 * trigger.qty <= base.qty
    deadline = trigger.t + 30
    prior = trigger.t
    for e in past[2:]:
        assert e.t >= prior
        if e.t - prior > 5:
            return "censored"
        if e.t >= deadline:
            return "expired"
        if sum(x.t == e.t for x in past) > 1:
            return "ambiguous"
        if e.px != base.px:
            return "displaced"
        if e.qty >= base.qty:
            return "refilled"
        prior = e.t
    return "censored" if cutoff - prior > 5 else "open"

def selftest():
    b = [Event(0, 100, 100), Event(1, 100, 40)]
    a = b + [Event(4,100,50), Event(7,100,100)]
    c = b + [Event(t,100,40) for t in range(6,32,5)]
    d = b + [Event(5,100,40)]
    moved = b + [Event(4,101,50), Event(7,100,100)]
    tied = b + [Event(4,100,100), Event(4,101,40)]
    assert a[-1] == moved[-1]
    assert d[-1].qty == c[-1].qty
    out = [outcome(e,31) for e in (a,moved,c,d,tied)]
    assert out == ["refilled","displaced","expired","censored","ambiguous"]
    assert outcome(a,3) == outcome(moved,3) == outcome(tied,3) == "open"
    assert all(outcome(e[:2],3)==outcome(e,3) for e in (a,moved,c,d,tied))
    print(" ".join(out), "future-prefix invariant")

if __name__ == "__main__":
    selftest()
