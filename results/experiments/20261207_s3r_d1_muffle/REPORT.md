# D1-288 MUFFLE — les contractions à volume élevé

[Protocole](../../../research/s3r_d1/PROTOCOL_288_MUFFLE.md) · [Code](../../../research/token_grammar/muffle_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines : candidat **54,606 %**, TWIN **54,521 %**, témoin de volume décalé **54,071 %**, compression sans filtre de volume **54,970 %**. Le candidat change 73 décisions ; écart +0,085 point devant TWIN (IC95 de −0,825 à +1,045). Il ne bat ni la compression seule ni le témoin décalé de façon démontrée. La meilleure valeur brute est un témoin, pas une grammaire validée. Ne pas sélectionner après mesure.

Deux relectures identiques, contrôles d'invariance, de lacune et de futur. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.muffle_d1 --out out/d1-288`.
