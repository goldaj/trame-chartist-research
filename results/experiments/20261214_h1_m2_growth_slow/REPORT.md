# À H+1, l’âge du millésime est à égalité avec CUT ; les valeurs de M2 dégradent

Précision équilibrée sur les mêmes origines pour toutes les branches; bornes à 5 % du delta dans le bootstrap par millésime, en points.

| Branche | 2020, 8 760 heures | Borne delta | 2021, 8 759 heures | Borne delta |
|---|---:|---:|---:|---:|
| CUT | 56,819 % | 0 | 53,813 % | 0 |
| Croissance 3 m | 54,482 % | −4,255 | 53,144 % | −1,137 |
| Croissance 12 m | 55,321 % | −2,380 | 53,350 % | −1,351 |
| Accélération | 54,904 % | −3,808 | 53,490 % | −0,630 |
| Âge | 56,832 % | −0,093 | 53,825 % | −0,028 |
| Millésime précédent | 56,253 % | −1,599 | 53,513 % | −0,435 |

L’âge gagne environ **0,01 point par année**, 20 réparations / 19 dégradations puis 33 / 32. Ce bras ne lit pas le montant de M2 ; son Brier est légèrement pire chaque année. Rien ne démontre un signal transférable. Ces milliers d'heures exposent à seulement **cinq éditions par année**, avec 11 éditions TRAIN ; ne pas assimiler origines et événements macro indépendants.

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60s python check.py CLASSEUR_PHILLY CUT_NPZ`. Le second argument est le fichier de prédictions CUT gelées ; les deux empreintes et le garde temporel sont vérifiés par le programme. Aucun prix, résultat par cas ou accès à la réserve.