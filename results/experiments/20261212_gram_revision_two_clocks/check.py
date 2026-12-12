from dataclasses import dataclass

@dataclass(frozen=True)
class Edition:
    key: str
    period: int
    at: int
    value: int

def sign(x):
    return int(x > 0) - int(x < 0)

def token(rows, t):
    events = {}
    for e in rows:
        if e.at > t:
            continue
        if e.key in events and events[e.key] != e:
            raise ValueError("conflicting edition")
        events[e.key] = e
    vintages, first, rev = {}, {}, None
    clocks = set()
    for e in sorted(events.values(), key=lambda e: (e.at, e.key)):
        if (e.period, e.at) in clocks:
            raise ValueError("ambiguous vintages")
        clocks.add((e.period,e.at))
        old = vintages.get(e.period)
        if old is not None and old.value != e.value:
            if rev is not None and rev[0] == e.at:
                raise ValueError("ambiguous last revision")
            rev = e.at, e.period, sign(e.value - old.value)
        first.setdefault(e.period,e.at)
        vintages[e.period] = e
    periods = sorted(vintages)
    if not periods:
        return None
    p = periods[-1]
    slope = sign(vintages[p].value - vintages[periods[-2]].value) if len(periods) > 1 else None
    return slope, t-first[p], None if rev is None else (rev[1], rev[2], t-rev[0])

if __name__ == "__main__":
    a,b,c,d = [Edition(*x) for x in [('a',1,5,100),('b',2,10,102),('c',1,20,104),('d',3,35,110)]]
    rows = [a,b,c,d]
    assert token(rows,4) is None
    assert token(rows,5) == (None,0,None)
    assert token(rows,19) == (1,9,None)
    assert token(rows,20) == (-1,10,(1,1,0))
    assert token(rows,24) == (-1,14,(1,1,4))
    assert token([a,b,d],24) == (1,14,None)
    assert token([a,b,c,c],24) == token(rows,24) == token(rows[::-1],24)
    assert token(rows,35) == (1,0,(1,1,15))
    for bad in (Edition('c',1,20,103),Edition('e',1,20,103),Edition('e',2,20,105)):
        try:
            token(rows+[bad],24)
        except ValueError:
            pass
        else:
            raise AssertionError("ambiguous or conflicting edition accepted")
    print("OK: 11 fixture assertions; slope +1 to -1, newer period age stays 14")
