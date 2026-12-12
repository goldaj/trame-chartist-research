import numpy as np
SEED = 20261212

def run():
    base = np.array([1]*35+[0]*15+[0]*30+[1]*20)
    model = np.array([1]*35+[0]*15+[1]*30+[0]*20)
    diff = model-base
    assert (base.mean(),model.mean(),diff.mean()) == (.55,.65,.1)
    assert np.array_equal(np.tile(np.repeat(diff,60), (2,1)).reshape(2,100,60)[:,:,0],np.tile(diff,(2,1)))
    for n in (100,6000):
        rng=np.random.default_rng(SEED)
        c=rng.multinomial(n, [.2,.5,.3], size=(10000,2))
        d=(c[:,:,2]-c[:,:,0]).mean(axis=1)/n
        print(n*2, np.quantile(d,[.025,.975]))
    print('BA',base.mean(),model.mean())
if __name__ == '__main__':
    run()
