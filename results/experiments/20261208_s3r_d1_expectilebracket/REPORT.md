# D1-626 EXPECTILEBRACKET — tester l'accord de deux pertes dissymétriques

**Aucun changement de direction par rapport à Ridge.** Attendre l'accord de signe des deux corrections d'expectile donne exactement la même direction que leur milieu sans filtre et que Ridge usuel. Tous obtiennent **53,995 %**, contre **54,521 %** pour TWIN, sur les mêmes 1 826 origines.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Ridge | 53,995 % | 0,247843 | 75 / 84 |
| Milieu | 53,995 % | 0,247849 | 75 / 84 |
| Accord d'expectiles | 53,995 % | 0,247848 | 75 / 84 |

Les corrections ont même signe sur 1 670 des 1 706 jours ajustés. Les 36 blocages ne changent aucune direction par rapport au milieu. Sur 810 jours, les régressions linéaires séparées croisent leurs sorties : la sortie .75 est inférieure à la .25. Leurs valeurs ne sont donc pas des bornes d'incertitude ordonnées. Écart contre TWIN −0,525 point, IC mensuel 95 % [−1,864 ; +0,776]. Modèle sans constante distincte par expectile et sans contrainte de non-croisement : le résultat ne tranche pas sur une architecture qui imposerait cet ordre.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/expectilebracket_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.expectilebracket_d1 sortie`. Vérifié : séparation sur fixture, cibles hors TRAIN sans effet et mutation au-delà de la fenêtre neutre. Replays exacts (0,81 et 0,54 s), JSON et prédictions privées. Aucun score de symbole, accès à 2022–26, ordre ni PnL.