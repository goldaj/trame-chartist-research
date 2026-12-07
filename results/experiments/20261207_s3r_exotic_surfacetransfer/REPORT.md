# H1-414 SURFACETRANSFER — couvrir de nouvelles formes ne suffit pas

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/surfacetransfer_h1.py) · [Agrégats](metrics.json) · [Tests synthétiques préalables](../20261207_s3r_exotic_typecheck/REPORT.md)

Les deux zigzags de trois heures sont exclus uniquement de l'ajustement des correcteurs. La référence CUT n'est pas réentraînée avec cette exclusion ; le test isole le transfert de la correction, pas celui de l'intégralité du pipeline. Les 43 800 origines restent au dénominateur, 40 920 ajustables. Parmi les 30 020 origines ajustées où apparaît une forme délibérément exclue, le type géométrique donne une règle connue pour **100 % des transitions**, contre **34,01 %** avec la forme elle-même. La couverture des transitions n'est pas l'exactitude de la prévision.

| Bras | Toutes origines | Sous-groupe formes inédites |
|---|---:|---:|
| CUT | 55,714 % | 55,697 % |
| Transition de type orientée | 55,572 % | 55,610 % |
| Transition de type sans orientation | 55,585 % | 55,618 % |
| Transition exacte de surface | 55,614 % | 55,677 % |

Orienté moins CUT, ensemble : −0,142 point (IC95 mensuel [−0,314 ; +0,020]), 772 réparations et 791 dégradations. Dans le sous-groupe, orienté moins surface : −0,067 point (IC [−0,282 ; +0,152]). Le transfert est visible dans le dictionnaire, **pas** dans la direction. Le sous-groupe appartient au même historique et ne valide rien indépendamment. Aucun seuil à retuner ici.

Bitstamp 2017–21, deux répétitions exactes, 20 h embargo, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207). Pas de réserve ouverte. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/surfacetransfer_h1.py exotic414/a`.
