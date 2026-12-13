from fractions import Fraction as F
import json
classes=(21289,22511)
correct=(11841,12563)
base=sum(F(k,2*n) for k,n in zip(correct,classes))
need=(F(3,5)-base)*2*min(classes)
n=-(-need.numerator//need.denominator)
C=(326,327,313)
FRA=(1771,23326,15649)
p=lambda c:float(100*(base+F(c,2*min(classes))))
print(json.dumps(dict(baseline_pct=float(100*base),classes=classes,correct=correct,required_perfect_min=n,changes=C,closures=FRA,per_arm_upper_pct=list(map(p,C)),union_changes_upper=sum(C),union_upper_pct=p(sum(C)),minimum_more_perfect=n-sum(C)),indent=2))
