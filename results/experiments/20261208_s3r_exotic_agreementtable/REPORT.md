# H1-702 AGREEMENTTABLE — estimer une correction par état complet

**Pas de gain.** À information identique, la table de 27 états change 2 399 décisions (1 189 corrections, 1 210 dégradations) et ne bat ni la moyenne de trois tables simples ni Ridge. Les 27 états apparaissent effectivement, aucune origine ajustée ne rencontre d'état complètement absent du passé, 406 en rencontrent un de moins de 30 occurrences.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Trois tables moyennées | 55,702 % | 0,245566 | 733 / 700 |
| Même table, ordre inversé | 55,705 % | 0,245690 | 1 107 / 1 079 |
| Ridge sur les mêmes états | 55,676 % | 0,245609 | 644 / 663 |
| Table jointe | 55,592 % | 0,245636 | 1 189 / 1 210 |

43 800 origines, 43 056 ajustées. Delta table jointe vs CUT −0,123 point, IC mensuel 95 % [−0,346 ; +0,114] ; vs moyenne −0,110 [−0,288 ; +0,066]. Les comptes bruts ne pondèrent pas la hausse et la non-hausse comme le fait l'exactitude équilibrée : un solde positif de décisions brutes ne suffit pas. Le meilleur Brier descriptif appartient à la variante additive. Le contrôle inversé utilise une fenêtre déjà close, pas une prévision à rebours. Pas de score de prochain symbole.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/agreementtable_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.agreementtable_h1 sortie`. Vérifié : états disjoints, repli vide, interaction pure sur fixture et mutation après coupe neutre. Replays 1,02 et 0,96 s, JSON et archives privées exacts. Aucune réserve 2022–26, aucun ordre ni conclusion de rentabilité.