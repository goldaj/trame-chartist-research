# Cycle 20 · SHEAF : 195 073 paramètres ne suffisent pas à améliorer la direction

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/8bebb4d6ca20d3be95183be7a50bbd0d84c01102/research/s3r_exotic/PROTOCOL_20_SHEAF.md). Même BTC H1 : 60 779 entraînement, 17 520 MONITOR. 16 entraînements (deux graines × deux architectures CPU × quatre encodeurs). Tous les bras ont 121 entrées nominales ; mêmes lots et initialisations par architecture et graine. Deux tailles : 2 241 et 195 073 paramètres. Colonnes redondantes ou nulles ne signifient pas autant de degrés de liberté utiles.

| Encodage | 2 241 paramètres | 195 073 paramètres | Brier à 195 073 |
|---|---:|---:|---:|
| Ancre + 20 rendements | 54,41 % | 54,20 % | 0,248384 |
| Ancre répliquée | 54,54 % | 54,32 % | 0,248770 |
| Sans relations inter-échelles | 54,12 % | 53,89 % | 0,249338 |
| SHEAF complet | 54,08 % | **53,84 %** (primaire) | 0,249688 |

Ridge de l'ancre 8 : **54,72 %** et Brier 0,247450. Primaire −0,88 pp contre le Ridge (IC 95 % apparié mensuel [−1,48 ; −0,27]) ; −0,48 contre l'ancre répliquée à taille égale [−1,13 ; +0,17] ; −0,05 contre l'ablation sans relations [−0,54 ; +0,49]. Aucun candidat promu. Passer de 2 241 à 195 073 paramètres sous ce programme d'entraînement ne démontre aucun bénéfice. Ce résultat ne dit pas que tous les réseaux profonds ou tous les budgets d'optimisation sont équivalents.

Tests des masques, du futur, des initialisations et lots appariés. Deux exécutions identiques octet pour octet pour métriques, cas bruts et poids. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.sheaf --out exotic20` sous Python 3.12.16 / NumPy 2.3.5 / torch 2.10.0+cpu. [Métriques et empreintes](metrics.json), données par cas et poids hors Git, aucun jeu réservé ouvert.

**Suite** : ne pas simplement grossir le MLP. Tester une grammaire qui apprenne quels sous-mots prédisent la direction (apprentissage supervisé de prototypes hors validation, paramètres bornés et contrôle non supervisé ATLAS). L'heure UTC et les rangs restent les contrôles frugaux.
