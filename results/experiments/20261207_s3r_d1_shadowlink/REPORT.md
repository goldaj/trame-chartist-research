# D1-289 SHADOWLINK — persistance des zones de mèches

[Protocole](../../../research/s3r_d1/PROTOCOL_289_SHADOWLINK.md) · [Code](../../../research/token_grammar/shadowlink_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines : mèches contiguës **53,876 %**, TWIN **54,521 %**, témoin retardé **53,987 %**, demi-corps **53,936 %**. Le candidat change 20 décisions ; écart −0,644 point contre TWIN (IC95 de −1,243 à −0,109). Il ne dépasse pas les témoins et détériore aussi le Brier contre TWIN. La persistance des niveaux de mèches telle que codée ne justifie pas une nouvelle règle.

Deux relectures identiques, contrôles d'invariance, lacune et futur. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.shadowlink_d1 --out out/d1-289`.
