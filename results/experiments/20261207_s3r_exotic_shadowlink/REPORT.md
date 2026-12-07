# H1-370 SHADOWLINK — persistance des zones de mèches sur 24 h

[Protocole](../../../research/s3r_exotic/PROTOCOL_370_SHADOWLINK.md) · [Code](../../../research/token_grammar/shadowlink_h1.py) · [Mesures](metrics.json)

Sur 43 800 origines, **55,699 %** contre **55,714 % CUT**, **55,703 %** pour les mèches retardées de trois heures et **55,687 %** pour les demi-corps. 51 décisions modifiées. L’écart de −0,015 point contre CUT (IC95 de −0,046 à +0,014) ne permet pas de retenir le signal. Le Brier est pratiquement inchangé. Pas de promotion sur l'un ou l'autre horizon.

Source H1 épinglée, fixtures invariance, coupure, trou et futur, deux relectures identiques. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.shadowlink_h1 --out out/h1-370`.
