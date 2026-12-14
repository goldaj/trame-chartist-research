# Le lexique d’activité H+1 se raréfie quand la marque « haute » sature

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| CUT | 56,819 % | 53,813 % | 53,813 % |
| Lettre conditionnée par activité | 56,659 % | 53,791 % | 53,836 % |
| Horloge sans signe aux mêmes fronts | 56,819 % | 53,750 % | 53,702 % |
| Marques d’apprentissage renversées | 56,783 % | 53,790 % | 53,779 % |
| Activité seule, sans signe parent | 56,754 % | 53,825 % | 53,585 % |

8 760 puis 8 759 origines ; fenêtres communes à tous les bras. La marque haute occupe **63,61 %** des cases des fenêtres 2020 et **96,58 %** en 2021 avec le seuil long, et encore **91,14 %** en 2021 avec le seuil appris sur 2020. Les fermetures strictes tombent de 693 à 120 avec le même seuil. La variante récente retrouve 284 fermetures et seulement 8 décisions changées (5 réparations / 3 dégradations ; borne basse du delta **−0,035 point**, Brier légèrement pire). Le +0,023 point récent ne se réplique pas sur le pli long.

Le résultat exploitable est le diagnostic de saturation de la marque, pas un gain de prévision. Une marque de rang sur historique causal compact serait un nouveau test à préenregistrer, et non une retouche du seuil sur ce cas.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ`. Inputs vérifiés et antérieurs à 2022, aucune sortie par origine ni réserve ouverte.