from itertools import product

def greedy(w):
    picked = []
    for i, wi in enumerate(w):
        if wi and (not picked or picked[-1] < i-1):
            picked.append(i)
    return sum(w[i] for i in picked)

def dynamic(w):
    a = b = 0
    for v in w:
        a, b = b, max(b, a+v)
    return b

def main():
    n = 8
    masks = [tuple(i for i in range(n) if (m>>i)&1)
             for m in range(1<<n) if not m & (m<<1)]
    losses = 0
    maxloss = 0
    beats_parity = 0
    for w in product(range(3), repeat=n):
        unit = tuple(int(v>0) for v in w)
        assert greedy(unit)==dynamic(unit)==max(sum(unit[i] for i in m) for m in masks)
        ideal = dynamic(w)
        assert ideal == max(sum(w[i] for i in m) for m in masks)
        observed = greedy(w)
        losses += observed < ideal
        maxloss = max(maxloss,ideal-observed)
        beats_parity += greedy(unit) > max(sum(unit[::2]),sum(unit[1::2]))
    for w in [(1,0,0,0,0,0,0,0),(1,2,0,0,0,0,0,0)]:
        opt = dynamic(w)
        assert all((0 in m)==(w[1]==0) for m in masks if sum(w[i] for i in m)==opt)
    print(n,3**n,len(masks),losses,maxloss,beats_parity)

if __name__=="__main__":
    main()
