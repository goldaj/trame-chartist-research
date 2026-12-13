# D1 · Les groupes de trois erreurs horaires n’aident pas TWIN

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu : caches CUT/TWIN épinglés, `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`, précontrôle `python research/trame_parallel/valid_midnight_marker.py` puis `python check.py`. Deux sorties agrégées identiques ; invariance d'une mutation future du label horaire pour une origine et des labels de score J+1 dans chaque pli validée. Les 24 H1 ne comprennent pas l’heure se terminant à l’origine du jour.

| Bras sur 1 826 jours, 1 704 ajustés | Direction équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Marges et bilans des erreurs | 52,723 % | 0,248377 | 67 / 102 |
| + nombre et âge des vrais triplets | 52,571 % | 0,248531 | 87 / 125 |
| + témoins tournés par demi-journée | 52,283 % | 0,248501 | 65 / 108 |

Un vrai triplet se ferme sur 1 123/1 704 jours. La rotation appariée change les champs sur 1 155. Réel − témoin **+0,288 point**, IC95 mois [−0,703 ; +1,334] ; réel − marges −0,153 [−1,185 ; +0,958] ; réel − TWIN −1,950 [−3,405 ; −0,457]. Fréquence et ordre des erreurs sont ici mesurables, sans preuve qu'ils aident à prévoir la direction par cette règle. L'état encode l’âge d’une fermeture passée, jamais sa durée future. Aucun choix d’autre longueur après coup, ni réserve.