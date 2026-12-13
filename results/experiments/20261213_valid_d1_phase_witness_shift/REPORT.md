# VALID : le témoin J+1 déplace aussi la distribution des rangs

[Protocole avant essai](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Rejeu : préparer les archives identiques à PHASE_MATCHED_RUNS et lancer `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python check.py`. Aucun label chargé ni nouvelle prédiction ajustée.

| Fragment ouvert | Jours appariés | Déplacement du rang moyen, baisse / hausse (points sur 100) | Variation totale jointe |
|---|---:|---:|---:|
| Tous | 1 706 | −0,578 / −0,695 | 6,21 % |
| Positif | 918 | −0,478 / −0,615 | 7,52 % |
| Non positif | 788 | −0,694 / −0,788 | 6,22 % |

Les marges et l'occupation appariées le sont toujours cas par cas. L'échange déterministe déplace les deux rangs vers le début en moyenne et laisse une différence de distribution mesurable à résolution fixée. Une permutation des mêmes vecteurs donne TV zéro (contrôle mathématique seulement). Cela précise la limite du témoin en [PHASE_MATCHED_RUNS](../20261213_d1_phase_matched_runs/REPORT.md), sans convertir le résultat directionnel négatif en gain. Un témoin futur peut utiliser la distribution conditionnelle estimée uniquement en TRAIN et publier son décalage hors TRAIN avant de prétendre isoler l'ordre. Réserve fermée.