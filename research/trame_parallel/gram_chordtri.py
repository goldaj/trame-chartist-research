"""CHORDTRI: purely synthetic proof-of-concept, stdlib only."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
import json


def crossing(x, y):
    a, b = x
    c, d = y
    return a < c < b < d or c < a < d < b


def triangle(positions):
    # The first two occurrences define each chord; later touches do not move it.
    chords = [ts[:2] for ts in positions.values() if len(ts) >= 2]
    return any(all(crossing(x, y) for x, y in combinations(triple, 2))
               for triple in combinations(chords, 3))


def emissions(word, cap=12):
    positions = defaultdict(list)
    age = 0
    out = []
    for i, symbol in enumerate(word, start=1):
        age += 1
        positions[symbol].append(i)
        yes = triangle(positions)
        if yes:
            out.append((i, age))
        if yes or age == cap:
            positions.clear()
            age = 0
    return out


def payload(word):
    return tuple(sorted(Counter(word).items())), word[0], word[-1]


def main():
    positive = "ABCABC"
    negative = "ABACBC"
    assert payload(positive) == payload(negative)
    assert emissions(positive) == [(6, 6)] and not emissions(negative)
    words = sorted(set(permutations("AABBCC")))
    groups = defaultdict(list)
    count = 0
    for word in words:
        pred = bool(emissions(word))
        assert not emissions(word[:5])
        assert pred == (word[:3] == word[3:] and len(set(word[:3])) == 3)
        count += pred
        groups[payload(word)].append(pred)
        for p in permutations("ABC"):
            relabel = dict(zip("ABC", p))
            assert emissions(word) == emissions(map(relabel.__getitem__, word))
    stream = negative * 2 + positive + "AAAAABBAAAAB" + positive
    result = emissions(stream)
    for k in range(len(stream) + 1):
        assert emissions(stream[:k]) == [x for x in result if x[0] <= k]
    print(json.dumps({
        "synthetic_words": len(words), "triangle_cuts_at_six": count,
        "duration_control_cuts_at_six": len(words),
        "content_classes": len(groups),
        "mixed_content_classes": sum(any(g) and not all(g) for g in groups.values()),
        "relabel_checks": 6 * len(words), "prefix_checks": len(stream) + 1,
        "synthetic_stream_emissions": result,
    }, indent=2))


if __name__ == "__main__":
    main()
