# D1-324 PAIRPENALTY — apprentissage sur deux cadrages, inférence sur un seul

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/pairpenalty_d1.py) · [Agrégats](metrics.json)

Ajouter une pénalité au Ridge lorsqu'un descripteur change sous déplacement d'une heure de la fenêtre d'apprentissage. La prévision reste faite sur la clôture standard dans toutes les variantes. Le témoin à sept heures est utile pour distinguer un changement de cadrage spécifique d'un effet de régularisation, mais son écart quadratique standard est plus de deux fois supérieur (0,377 vs 0,169, en unités de descripteurs). Ce n'est donc pas un témoin apparié en intensité.

1 826 jours, 1 706 ajustables. La pénalité une heure atteint **54,258 %**, sans pénalité **53,851 %**, témoin sept heures **54,351 %**, **TWIN 54,521 %**. Différences une heure contre Ridge non pénalisé : +0,407 point (IC95 mensuel [−0,255 ; +1,046]) ; contre TWIN −0,263 point [−1,689 ; +1,244]. 92 corrections, 98 dégradations ; Brier 0,247721 contre 0,247736 TWIN et 0,247693 témoin. Aucune amélioration établie sur la cible. Ne pas sélectionner un autre poids sur le même lot.

Fixtures : réduction d'un seul coefficient affecté, zéro pénalité identique à Ridge, labels du futur sans effet, invariance de prix et d'échelle. Bitstamp 2017–2021, empreintes dans les agrégats, seed bootstrap 20261207, 2 000 rééchantillonnages mensuels, embargo 20 jours. Deux exécutions identiques, réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/pairpenalty_d1.py --out daily324/a`.
