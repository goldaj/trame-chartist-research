# J+1 · La remise à zéro émet rarement et ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | Jours | TWIN | Polarité reprise | Net même masque | Dernier même masque | Tous les candidats | Borne basse reprise − TWIN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| long (45 reprises) | 2020 | 366 | 56.696 % | 56.046 % | 56.046 % | 55.722 % | 56.460 % | -1.528 pt |
| long (45 reprises) | 2021 | 364 | 55.838 % | 55.558 % | 55.838 % | 56.669 % | 55.838 % | -1.108 pt |
| near (15 reprises) | 2021 | 364 | 55.838 % | 55.851 % | 55.838 % | 55.558 % | 55.863 % | -0.019 pt |

Le marqueur UTC préalable est conforme. En 2020/2021, 36/28 déséquilibres initiaux satisfont le contrat des deux blocs, puis la remise à zéro émet 15/9 fois, la moyenne cumulative 2/1 et le tri local 20/16. Le modèle long ne change que quatre décisions en 2020 et trois en 2021, respectivement 1/3 et 1/2 corrections/dégradations. L’ajustement récent change deux décisions, 1/1 : le delta de BA est un effet des poids de classe, pas une amélioration brute du nombre de bonnes directions.

À même masque, le dernier mouvement est le meilleur score ponctuel en 2021 (56,669 %) mais cinq cas changent, l’incertitude recouvre zéro et la même version est sous TWIN en 2020. L’ajout à tous les candidats ne confirme pas d’avantage. Pas de promotion : support quotidien trop maigre pour en déduire une règle stable. Réexécution sur fichiers épinglés par `python check.py DOSSIER_MINUTES TWIN.npz` après contrôle minuit ; aucune réserve, donnée unitaire ni ordre.
