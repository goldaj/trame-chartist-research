from itertools import product

def ledger(w):
    rem=debt=peak=first=0
    delta=[]
    for i,x in enumerate(w,1):
        next_rem=(rem+x+1)%3-1
        e=(rem+x-next_rem)//3-(x+1)//3
        rem=next_rem
        delta.append(e)
        debt+=e
        peak=max(peak,abs(debt))
        if not first and i>=4 and rem==debt==0 and any(delta):
            first=i
    return rem,debt,peak,delta,first

def run():
    eligible=changed=0
    for w in product((-2,-1,1,2),repeat=8):
        rem,debt,peak,d,a=ledger(w)
        if rem or debt:
            continue
        eligible+=1
        rr,rd,rp,rev,b=ledger(w[::-1])
        assert rr==rd==0 and rp==peak and rev==d[::-1]
        assert sum(e!=0 for e in d)!=1
        changed+=a!=b
    assert (eligible,changed)==(17920,8192)
    return eligible,changed

if __name__=="__main__":
    print(run())
