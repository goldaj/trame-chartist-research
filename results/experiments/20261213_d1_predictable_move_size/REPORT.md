# D1 · Le risque prévisible concentre une partie, pas la totalité, de l’avantage TWIN

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **1 826 jours**, dont 1 261 (69,06 %) avec mouvement absolu d’au moins 1 % logarithmique. Ces jours connus **après** coup représentent 68,86 % de la masse équilibrée et **3,614 sur les 4,521 points** de TWIN au-dessus de 50 % (79,95 %). Le score TWIN sur l'ensemble est inchangé : 54,521 %.

| Estimation de l’amplitude au départ | AUC amplitude | Brier amplitude | Jours signalés | Parmi signalés : ≥1 % | Points d’avantage TWIN capturés |
|---|---:|---:|---:|---:|---:|
| Risque sur 7/20 jours + amplitude de la journée close | 64,73 % | 0,20391 | 406 (22,23 %) | 80,54 % | 1,563 |
| Dernier rendement absolu | 57,61 % | 0,21635 | 450 (24,64 %) | 76,22 % | 1,335 |
| Calendrier seul | 53,45 % | 0,21874 | 522 (28,59 %) | 70,50 % | 1,056 |

Avec le seuil réglé au quantile 80 % du TRAIN, le premier bras repère **25,93 %** des grands mouvements réalisés. Ses 406 jours pèsent **22,30 %** de la masse équilibrée et captent **34,58 %** de l'avantage directionnel de TWIN. Comparaisons descriptives, couvertures différentes : ce n'est pas une preuve d'amélioration directionnelle ni d'une bonne règle d'abstention. **Décision :** l'amplitude future est partiellement reconnaissable au départ, mais celle-ci n'identifie pas à elle seule les erreurs de TWIN. Le test suivant doit mesurer la discrimination réparation/dégradation sur désaccords, à couverture appariée, avant de toucher au seuil. Contrôles de préfixe, UTC, empreintes et rejeu TWIN réussis ; réserve fermée, rien d’individuel publié.
