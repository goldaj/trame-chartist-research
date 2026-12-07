# D1-327 DAYSTENCIL — des couloirs mieux alignés, pas de meilleur signal

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/daystencil_d1.py) · [Agrégats](metrics.json)

Les deux jours UTC complétés sont résumés par quatre couloirs de six heures. Après normalisation à chaque ouverture et amplitude quotidienne, la part d'intervalle commune est de **26,25 %** à créneau identique contre **21,86 %** après rotation de douze heures. La fixture conserve l'ensemble des couloirs tout en détruisant leur correspondance, et confirme l'invariance d'échelle et du futur. Cette proximité géométrique ne garantit pas de prévision.

1 826 origines, 1 706 ajustées. Précision équilibrée : **52,682 %** par couloirs assortis, **52,385 %** marges seules, **52,021 %** rotation, **54,521 % TWIN**. Face à TWIN : −1,838 point (IC95 mensuel [−3,789 ; +0,190]), 131 décisions réparées et 161 abîmées. Face à rotation : +0,661 point [−0,741 ; +2,094]. Brier 0,248654 contre 0,247736 TWIN, pas de progrès directionnel ni probabiliste. Aucun reparamétrage des créneaux sur ce lot.

Bitstamp 2017–2021, empreintes dans les agrégats, seed bootstrap 20261207 et 2 000 rééchantillonnages mensuels, embargo 20 jours, minimum 90 TRAIN, deux répétitions identiques. Réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/daystencil_d1.py daily327/a`.
