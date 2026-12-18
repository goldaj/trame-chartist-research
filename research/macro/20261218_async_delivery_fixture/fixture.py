"""Synthetic ASYNC measurement: availability is not event age."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Quote:
    observed: int
    received: int | None
    price: int

def qualify(quotes, cutoff, coverage='unknown'):
    if any(q.received is not None and q.received < q.observed for q in quotes):
        raise ValueError('impossible source clock')
    visible = sorted((q for q in quotes if q.received is not None
                     and q.received <= cutoff and q.observed <= cutoff),
                     key=lambda q:(q.observed,q.received))
    if not visible:
        return ('no_qualified_observation',None,None)
    q=visible[-1]
    age=cutoff-q.observed
    if age > 60:
        return ('stale_closed' if coverage=='closed' else 'stale_unknown',age,None)
    state='returned' if len(visible)>1 and q.observed-visible[-2].observed>60 else 'fresh'
    return state,age,q.price

def close_only(quotes, cutoff):
    return max(q.price for q in quotes if q.observed<=cutoff)

old=Quote(0,0,100)
early=Quote(90,95,101)
late=Quote(90,105,101)
assert close_only([old,early],100)==close_only([old,late],100)
assert qualify([old,early],100)==('returned',10,101)
assert qualify([old,late],100)==('stale_unknown',100,None)
assert qualify([old,late],105)==('returned',15,101)
assert qualify([old,Quote(90,None,101)],100)==('stale_unknown',100,None)
assert qualify([old,late],100,'closed')==('stale_closed',100,None)
assert qualify([old,early,Quote(99,101,110)],100)==qualify([old,early],100)
assert qualify([Quote(90,None,101)],100)==('no_qualified_observation',None,None)
try:
    qualify([Quote(90,89,101)],100)
except ValueError:
    pass
else:
    raise AssertionError('impossible timestamps accepted')
print('Eight synthetic assertions pass; no market series loaded.')
