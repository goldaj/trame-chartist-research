from datetime import datetime, timezone
from urllib.parse import urlencode

dates=("2019-07-01","2019-07-02")
lo,hi=[int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp()) for x in dates]
assert lo==1561939200 and hi==1562025600
print("https://futures.kraken.com/api/charts/v1/analytics/PI_XBTUSD/funding?"+urlencode({"since":lo,"to":hi,"interval":14400}))
