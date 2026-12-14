from itertools import product
from collections import Counter
import json

def last(values,epochs):
    return next((v for v,e in zip(values[::-1],epochs[::-1]) if e=="B"),None)
def main():
    c=Counter();fixture=None
    for v in product((-1,1),repeat=3):
        worlds=list(product("AB",repeat=3))
        q={last(v,k) for k in worlds}
        limited={last(v,k) for k in worlds if k[1:]==("B","B")}
        assert limited=={v[-1]}
        c["observable_patterns"]+=1
        c["last_after_wait_assigned"]+=1
        c["all_worlds_have_unambiguous_rate"]+=len(q)==1 and None not in q
        c["has_undefined_world"]+=None in q
        c["opposite_B_sign_world_exists"]+=-v[-1] in q
        c["guaranteed_no_late_A_certifies"]+=len(limited)==1
        for snap in (-1,1):
            new={last(v+(snap,),k+("B",)) for k in worlds}
            assert new=={snap}
            c["explicit_snapshot_certifies"]+=1
        if fixture is None and {-1,1}<=q:
            fixture=dict(received_rates=v,epoch_announcement_after=1,
              world_plus=next(k for k in worlds if last(v,k)==1),
              world_minus=next(k for k in worlds if last(v,k)==-1))
    print(json.dumps(dict(metrics=c,example=fixture),indent=2))
if __name__=="__main__":main()
