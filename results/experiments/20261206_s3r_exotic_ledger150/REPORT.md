# H1-154 · LEDGER150

**Aucun gain confirmé dans le lot H1-101 à H1-153.** L'audit de 48 archives, plus CUT, retrouve **330 vecteurs appariés sur les mêmes 43 800 origines** : **195 profils de probabilité distincts** et **193 suites de décisions distinctes**. Compter les exécutions seules aurait surestimé la diversité des essais.

| Mesure | Meilleur point du lot | CUT | Gain au point | Borne inférieure simultanée du gain |
|---|---:|---:|---:|---:|
| Direction équilibrée | 55,764 % (135 BASISCORR) | 55,714 % | +0,050 point | −0,811 point |
| Brier, plus bas = mieux | 0,245398 (112 RELIC riche) | 0,245642 | +0,000244 | −0,000795 |

Les deux maxima viennent de modèles différents. **Zéro** candidat ou témoin a une borne positive dans l’une ou l’autre métrique après prise en compte du lot ; zéro satisfait en plus quatre années strictement meilleures. L'enveloppe descriptive supérieure simultanée du meilleur score de direction dans ce lot est **56,66 %**. Elle n'est ni une limite du marché ni un résultat indépendant : ces dates ont déjà servi plusieurs fois à explorer les variantes.

Archives sans vecteur par occurrence (diagnostics agrégés) : 110, 120, 122, 132, 139. Aucun format valide n'est écarté à cause de son score et aucun exemple n'est republié. Cet audit étend le travail de CENTURY sur le lot suivant ; il ne fusionne pas les deux familles pour inventer une seule borne ni une nouvelle période. Suite : donner la priorité à des entrées ou hypothèses réellement distinctes et garder la validation indépendante préspécifiée.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_154_LEDGER150.md) · [Code](../../../research/s3r_exotic/ledger150.py) · [Agrégats, leaders et empreintes](metrics.json). Fixtures d'alias et parité au bootstrap passées ; double exécution exacte. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.ledger150 --out exotic154`. Aucun prix ni nouvelle donnée ; réserves intactes.
