# D1-481 PRINTTEXTURE

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/printtexture_d1.py). Le volume et le nombre d’échanges ont chacun une médiane des six premières heures. Le token note les désaccords et leurs bascules dans les six suivantes. Ni taille d'un échange précis, ni sens d’initiation déduit. Rotation du signe du comptage à marges inchangées ; fixture et mutation après frontière vérifiées. 53 ZIP Binance vérifiés, 38 165 barres complètes en cache, sans comblement.

1 584 jours couverts sur 1 826, 1 451 ajustables (cibles à partir de janvier 2018). La rotation change 920 tokens et 47 décisions. Seulement 18 décisions diffèrent du bras des marges. Sur support commun, précision équilibrée **52,099 %**, rotation 52,138 %, marges 52,487 %, TWIN **53,896 %**. Delta TWIN −1,796 point, IC95 % par mois [−3,084 ; −0,524]. Sur toute la cohorte, **53,088 % contre 54,521 %**, IC [−2,499 ; −0,399] point. Brier sur support 0,249477 contre 0,249131. Ce signal n’améliore pas la direction dans cet essai.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.printtexture_d1 daily481/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
