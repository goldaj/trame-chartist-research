# H+1 · Les VWAP par sens n’améliorent pas CUT sur ce lot

Sur **8 735 heures communes de 2021**, ajouter la différence des prix moyens pondérés par volume entre achats et ventes agressifs donne **53,712 %**, contre **53,789 % CUT**. 102 erreurs corrigées et 109 dégradations ; écart **−0,077 point**, IC mensuel **[−0,393 ; +0,250]**. Le signe du champ ajouté ne coïncide qu’à **49,85 %** avec le signe du rendement spot de sa barre. C’est une différence observable dans les agrégats, pas une preuve d’indépendance ou une mesure des conditions d’exécution.

| Bras apparié | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT | 53,789 % | 0,248240 |
| Quatre champs de marché seuls | 53,644 % | 0,248134 |
| + différence de VWAP par sens, actuelle | 53,712 % | 0,248136 |
| + même différence retardée d'une heure | 53,607 % | 0,248247 |
| + volume total | 53,540 % | 0,248147 |

Le vrai champ bat nominalement les ajouts contrôles, mais les intervalles traversent zéro. Le contraste de +0,068 point avec le socle est incertain et son Brier n’est pas meilleur. Les moyennes acheteur et vendeur reproduisent le VWAP total par pondération, mais leur différence n’est pas reconstructible à partir du total seul. Ne pas traiter deux montants de la même barre comme des périodes indépendantes ni la garde d'une heure comme une preuve de réception.

**8 708 heures TRAIN** en 2020, embargo 20 heures. Empreintes des 24 archives officielles vérifiées ; sept lignes sans preuve de clôture H1 exacte sont retirées avant fit dans tous les bras. Deux replays identiques ; aucun prix ou résultat individuel publié, réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Exclusions](AMENDMENT.md) · [Code](replay.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar python <chemin-vers-replay.py>` depuis le checkout des sources historiques.
