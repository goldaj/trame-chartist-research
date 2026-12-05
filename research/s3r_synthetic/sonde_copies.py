"""Post-hoc mechanism probe: identical features can change a random splitter."""
from __future__ import annotations

import json
import numpy as np
from sklearn.tree import DecisionTreeClassifier, ExtraTreeClassifier


def main():
    x=np.linspace(0,1,1001).reshape(-1,1)
    y=(x[:,0]>=.31).astype(int)
    out={}
    for est in (ExtraTreeClassifier,DecisionTreeClassifier):
        out[est.__name__]={}
        for copies in (1,6):
            z=np.repeat(x,copies,axis=1)
            offset=[]
            accuracy=[]
            for seed in range(128):
                model=est(max_depth=1,max_features=None,random_state=seed).fit(z,y)
                offset.append(abs(model.tree_.threshold[0]-.31))
                accuracy.append(model.score(z,y))
            out[est.__name__][str(copies)]={"mean_threshold_abs_gap":float(np.mean(offset)),
                                            "mean_fit_accuracy":float(np.mean(accuracy))}
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
