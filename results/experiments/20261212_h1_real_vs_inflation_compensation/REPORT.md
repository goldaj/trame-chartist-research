# H+1 · Séparer taux réel et compensation d’inflation n’améliore pas CUT

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **6 551 h** communes de janvier à septembre 2021, **190 changements** quotidiens distincts (2 057 h TRAIN fin 2020). La lettre certifiée distingue une composante dominante à **2 184** de ces heures ; le reste reste indéterminé pour la lettre, pas pour les valeurs numériques. Source [Trésor](https://home.treasury.gov/system/files/221/fy2021-mc-vs-hs-combined.csv), méthode officielle de l'époque, archive comparative utilisée sans ses colonnes recalculées. Disponibilité simulée au lendemain 06 h UTC.

| Lecture | Précision équilibrée |
|---|---:|
| CUT | 53,064 % |
| Variation nominale seule | 53,112 % |
| Variation réelle seule | 52,927 % |
| Compensation seule | 52,969 % |
| Réel et compensation | 53,081 % |
| Paire + lettre de dominance ponctuelle | 53,081 % |
| Paire + lettre de dominance certifiée | 53,023 % |
| Paire retardée d'une séance | 52,959 % |

L'écart nominal seul vs CUT reste compatible avec zéro (IC 95 % par semaine : **[−0,163 ; +0,262] point**). La paire ne démontre ni gain contre CUT ni gain contre sa version retardée. Les 41 corrections de la lettre certifiée coûtent 44 nouvelles erreurs. La compensation n'est pas assimilée à une anticipation pure ; nominal seul et paire sont de vrais témoins différents, pas trois variables indépendantes. Pas de promotion, réserve intacte. 
   
Rejeu : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py fy2021-mc-vs-hs-combined.csv`. Empreintes du corpus, du repère et du fichier officiel contrôlées dans le code ; accord des préfixes avant/après coupure.
