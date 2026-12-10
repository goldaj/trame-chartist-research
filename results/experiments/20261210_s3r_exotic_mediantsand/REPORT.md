# H1-963 · Les ratios encadrés exactement n'apportent pas de gain
Une clôture signale que le rapport cumulé corps/(corps+mèche), quantifié en entiers, est la médiante exacte des plus proches fractions antérieures qui l'encadrent. Deux mots de même multiensemble peuvent fermer différemment, et prolonger un préfixe ne modifie pas ses fermetures.

La règle se déclenche sur **18 815 des 43 800 origines**. Elle donne **55,691 %** contre **55,714 % CUT** (−0,024 point ; IC par mois [−0,116 ; +0,064]), avec 347 décisions modifiées. L'encadrement par les extrêmes donne 55,684 % ; inverser les ratios seuls, en gardant le signe à son heure pour dissocier les deux lectures, donne 55,688 % ; l'ablation des frontières, 55,695 %. Pas de gain établi.

Deux replays identiques, labels et seuil inchangés, bougies strictement closes, réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/mediantsand_h1_963.py /tmp/mediantsand963`.
