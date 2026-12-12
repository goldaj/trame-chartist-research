# D1 : accentuer les grandes amplitudes en TRAIN ne bat ni TWIN ni le témoin inverse

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Précontrôle D1 UTC réussi. 1 785 origines TRAIN, 1 826 MONITOR, mêmes matrices de 12 champs et mêmes labels binaires ; pondérations normalisées par classe. Seules les pondérations de la fonction objectif changent.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54.521 % | 0.247736 |
| unit | 53.054 % | 0.247984 |
| large | 53.461 % | 0.248100 |
| small | 53.758 % | 0.247859 |

Le bras grandes amplitudes est au-dessus de poids uniformes de +0,407 point (IC95 mensuel apparié [−0,241 ; +1,002]), mais sous le témoin inverse de −0,297 point ([−1,377 ; +0,705]) et sous TWIN de −1,060 point ([−2,289 ; +0,199]). Contre TWIN : 50 erreurs réparées, 70 ajoutées. Le Brier se dégrade également. L'hypothèse ne passe pas sur cette représentation ; ni promotion du bras petites amplitudes ni conclusion universelle sur ce type de pondération.

Rejeu sur la cohorte gelée : `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Les amplitudes utilisées sont celles de labels TRAIN arrivés avant la purge ; aucune amplitude de MONITOR n'est consultée pour les poids. Après normalisation, les poids ne sont pas strictement bornés par les bornes initiales, comme l'indiquent les agrégats. Réserve fermée.
