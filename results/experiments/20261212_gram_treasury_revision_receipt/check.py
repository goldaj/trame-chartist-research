from itertools import groupby,permutations

def replay(rows,cut):
    latest={}; trace=[]; prev=None; keyprev=None; valprev=None; observed={}
    for now,batch in groupby(sorted(r for r in rows if r[0]<=cut),key=lambda x:x[0]):
        for t,k,rev,method,value in batch:
            key=k,rev
            assert key not in observed or observed[key]==(method,value)
            observed[key]=(method,value)
            if k not in latest or rev>latest[k][0]:latest[k]=(rev,method,value)
        ids=tuple(sorted(latest)[-3:])
        if len(ids)<3 or ids[2]-ids[0]!=2 or len({latest[k][1] for k in ids})!=1:
            if prev is not None:trace.append((now,'unavailable',ids,None))
            prev=keyprev=valprev=None
            continue
        versions=tuple(latest[k][0] for k in ids)
        values=tuple(latest[k][2] for k in ids)
        visible=(ids,versions,values)
        if visible==prev:continue
        reason='window' if ids!=keyprev else ('revision' if values!=valprev else 'same-value receipt')
        trace.append((now,reason,ids,(values[1]-values[0],values[2]-values[1])))
        prev,keyprev,valprev=visible,ids,values
    return trace
def main():
    before=[(1,1,1,'H',0),(2,2,1,'H',4),(3,3,1,'H',3),(4,4,1,'H',6)]
    batch=[(6,3,2,'H',5),(6,2,2,'H',4),(6,3,2,'H',5)]
    after=[(5,1,2,'H',99),(7,3,3,'H',5),(8,5,1,'M',7),(9,7,1,'M',8),(10,8,1,'M',9),(11,9,1,'M',10)]
    rows=before+batch+after
    trace=replay(rows,11)
    assert all(replay(before+list(p)+after,11)==trace for p in permutations(batch))
    for k in range(1,12):
        assert replay(rows,k)==[e for e in trace if e[0]<=k]
    assert [r[:2] for r in trace]==[(3,'window'),(4,'window'),(6,'revision'),
                    (7,'same-value receipt'),(8,'unavailable'),(11,'window')]
    assert trace[1][-1]==(-1,3) and trace[2][-1]==(1,1)
    final_table_as_of_4=replay(before[:2]+[(3,3,3,'H',5)]+before[3:],4)
    assert final_table_as_of_4[-1][-1]!=trace[1][-1]
    print('atomic replay events',[(t,k) for t,k,_,_ in trace],
          'premature change with final table',final_table_as_of_4[-1][-1], 'original',trace[1][-1])
if __name__=='__main__':main()
