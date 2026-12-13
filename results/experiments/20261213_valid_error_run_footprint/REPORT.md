# VALID · Empreinte de la correction par triplets d’erreurs H1

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu : mêmes empreintes D1/CUT que le [pilote](../20261213_d1_h1_error_run/REPORT.md), précontrôle UTC `python research/trame_parallel/valid_midnight_marker.py`, puis `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python check.py`. Résultats agrégés du pilote reproduits.

| État du motif (par rapport aux marges) | Jours | Bascules | Réparées | Dégradées |
|---|---:|---:|---:|---:|
| Triplet clos présent | 1 123 | 75 | 31 | 44 |
| Ajusté mais aucun triplet clos | 581 | 46 | 28 | 18 |
| Repli | 122 | 0 | 0 | 0 |

**38,02 %** des bascules se produisent sans triplet clos, où leur effet en nombre de décisions est positif. À présence d'une fermeture, le contraste en compte de décisions est négatif. Conserver les probabilités du vrai modèle seulement sur le masque actif et laisser les marges ailleurs donne **52,206 %**, contre **52,571 %** sans masque, **52,723 %** marges seules et **54,521 %** TWIN. Écart du bras local contre marges −0,518 point, IC95 mensuel [−1,460 ; +0,474] ; contre TWIN −2,315 [−3,941 ; −0,685].

L’absence de fermeture peut déjà être un état informatif, et le refit partagé déplace les coefficients : l'audit n'identifie pas la part causale de chaque mécanisme. Il dit que les bonnes corrections observées ne doivent pas être attribuées simplement à la fermeture du motif. Pas de nouvel ajustement supplémentaire ni de sélection ; réserve fermée.