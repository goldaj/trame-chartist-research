"""Conservative join for observation values with exact VERSION receipt evidence."""
from datetime import datetime, date, timezone
from zoneinfo import ZoneInfo
NY=ZoneInfo("America/New_York")
CUT=datetime(2022,1,1,tzinfo=timezone.utc)

def exact(s):
    if not isinstance(s,str): return None
    try: t=datetime.fromisoformat(s)
    except ValueError: return None
    if t.tzinfo is None or t.utcoffset() is None: return None
    return t.astimezone(timezone.utc)

def known_record(rows, origin, max_age_days=14):
    """Return latest qualified version and observation age; otherwise None.

    Evidence attachment and the value hash must be supplied by a source audit:
    this function enforces only admissibility, not external provenance.
    Mixing source/product series in rows is forbidden by the caller.
    """
    t=exact(origin)
    if t is None or t>=CUT or max_age_days<0: return None
    day=t.astimezone(NY).date()
    valid=[]
    for row in rows:
        try: obs=date.fromisoformat(row.get("observation_date",""))
        except (ValueError,TypeError): continue
        age=(day-obs).days
        stamp=exact(row.get("available_at"))
        if age<0 or age>max_age_days or stamp is None or stamp>t: continue
        if not (row.get("version_id") and row.get("receipt_source")): continue
        vint=row.get("version_not_before_date")
        if vint:
            try: first_day=date.fromisoformat(vint)
            except ValueError: continue
            if stamp.astimezone(NY).date()<first_day: continue
        if stamp.astimezone(NY).date()<obs: continue
        valid.append((obs,stamp,age,row))
    if not valid: return None
    k=max((a,b) for a,b,_,_ in valid)
    candidates=[(age,row) for a,b,age,row in valid if (a,b)==k]
    if len({r.get("version_id") for _,r in candidates})!=1: return None
    # If two otherwise identical keys conflict on archived content, do not pick
    # whichever happened to arrive last in the input list.
    if any(r!=candidates[0][1] for _,r in candidates): return None
    return candidates[0][1],candidates[0][0]
