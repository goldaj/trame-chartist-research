from dataclasses import dataclass
from datetime import datetime,timezone
DAY=24*3600
H=3600
def t(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
END=t('2022-01-01')
@dataclass(frozen=True)
class Packet:
    label:int
    received:int|None
    version:int
    value:int
def word(packets,origin,previous=None,buffer=2*H,ttl=2*DAY):
    slots={}
    for p in packets:
        assert p.label%DAY==0
        fix=p.label+DAY
        if fix>=END or p.received is None:continue
        door=max(p.received,fix)+buffer
        if door>origin:continue
        old=slots.get(p.label)
        if old is None or old[1]<p.version:slots[p.label]=(door,p.version,p.value)
    if not slots:return None
    d=max(slots)
    door,v,p=slots[d]
    if origin-door>=ttl:return None
    update=(d,v)!=(previous[:2] if previous else None)
    return d,v,p,origin-door,update
def run():
    x=t('2021-12-27')
    rows=[Packet(x,x+DAY,1,7),Packet(x+DAY,x+2*DAY+3*H,1,7),
          Packet(x+DAY,x+3*DAY+1*H,2,9),Packet(x+4*DAY,x+5*DAY,1,900)]
    a=word(rows,x+2*DAY+2*H)
    assert a[:3]==(x,1,7)
    b=word(rows,x+2*DAY+5*H,a)
    assert b[0]==x+DAY and b[2]==a[2] and b[3]==0 and b[4]
    c=word(rows,x+3*DAY+3*H,b)
    assert c[:3]==(x+DAY,2,9) and c[4]
    assert word(rows,END+3*H)==word(rows[:-1],END+3*H)
    assert word(rows,END+20*H) is None
    late=[*rows[:2],Packet(x+DAY,x+3*DAY+H,2,10000),rows[-1]]
    assert word(rows,x+3*DAY, b)==word(late,x+3*DAY,b)
    print('pre-release falls back; same value emits age reset; later correction intact; reserved fixing rejected')
if __name__=='__main__':run()
