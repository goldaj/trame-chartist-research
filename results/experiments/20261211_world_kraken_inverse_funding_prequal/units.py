from decimal import Decimal
from datetime import date
samples=('0.00007182407','-0.000084873103125')
for x in samples: print(float(Decimal(x)*10000),float(Decimal(x)*40000))
assert (date(2019,10,1)-date(2018,9,1)).days==395
