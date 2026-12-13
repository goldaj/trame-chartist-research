from itertools import product

T = 2


def token(regime, prefix):
    return regime, "close" not in prefix


def dataset(null=False):
    for regime, y in product((0, 1), repeat=2):
        n = 50 if null else (90 if regime == y else 10)
        for i in range(100):
            close = 3 if i < n else 1
            event = ["close" if s == close else "_" for s in range(1, 5)]
            g, open_ = token(regime, event[:T])
            if close > T:
                late = ["_", "_", "_", "close"]
                assert token(regime, late[:T]) == (g, open_)
            yield g, open_, y


def balanced(rows, fn):
    return sum(sum(fn(g,s)==y for g,s,z in rows if z==y)
               /sum(z==y for g,s,z in rows) for y in (0,1))/2


def main():
    methods = {
        "etat_seul": lambda g,s: int(s),
        "regime_seul": lambda g,s: g,
        "interaction": lambda g,s: g if s else 1-g,
        "inverse": lambda g,s: 1-g if s else g,
    }
    for null in (False, True):
        data = list(dataset(null))
        opened = [p for p in data if p[1]]
        assert len(data) == 400 and len(opened) == 200
        got = [(round(100*balanced(data,fn)),round(100*balanced(opened,fn)))
               for fn in methods.values()]
        assert got == ([(50, 50)]*4 if null else [(50, 50),(50, 90),(90, 90),(10, 10)])
        print("null" if null else "mechanism",dict(zip(methods,got)))
    print("400 trajectories each; 200 open each; prefix invariance checked")


if __name__ == "__main__":
    main()

