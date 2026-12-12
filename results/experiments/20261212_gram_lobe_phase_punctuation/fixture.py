from collections import defaultdict
from itertools import product

def parse(xs):
    pending, length, mass, moment = 0, 0, 0, 0
    prev, events = None, []
    for t, x in enumerate(xs):
        side = (x > 0) - (x < 0)
        if pending and side != pending:
            d = 2*moment - (length-1)*mass
            current = (pending, (d > 0) - (d < 0))
            if prev and current[0]*prev[0] == -1 and current[1]*prev[1] == -1:
                events.append(t)
                prev = None
            else:
                prev = current
            length, mass, moment = 0, 0, 0
        if side:
            moment += length*abs(x)
            mass += abs(x)
            length += 1
        pending = side
    return events

def main():
    grouped = defaultdict(dict)
    yes = checks = 0
    for v in product(range(1,4), repeat=6):
        x = tuple(v[:3])+tuple(-a for a in v[3:])+(0,)
        e = parse(x)
        assert e == parse(tuple(-a for a in x))
        for n in range(8):
            assert parse(x[:n]) == [t for t in e if t < n]
            checks += 1
        assert e in ([], [6])
        key = tuple(sorted(v[:3])), tuple(sorted(v[3:]))
        grouped[key][bool(e)] = x
        yes += bool(e)
    collisions = [g for g in grouped.values() if len(g) == 2]
    print(dict(words=3**6, closures=yes, fixed_closures=3**6,
               groups=len(grouped), mixed=len(collisions), prefix_checks=checks,
               example=collisions[0]))

if __name__ == "__main__":
    main()
