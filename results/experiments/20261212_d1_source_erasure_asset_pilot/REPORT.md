# J+1 : 60,583 % sur le pilote BTC/ETH/PAXG, pas de confirmation

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **174 jours TRAIN** au premier semestre 2021, **147 jours MONITOR** répartis sur cinq mois du second semestre 2021 (pas de juillet exploitable). Les 24 paquets d'entrée sont complets et disponibles avec **une heure de retard** sur leur clôture. Cible, seuil et jours communs. PAXG reste un proxy de l’or, pas le contrat natif Hyperliquid.

| Variante | Précision équilibrée | Corrections / nouvelles erreurs | Brier ↓ |
|---|---:|---:|---:|
| TWIN | 57,806 % | — | 0,249387 |
| Momentum BTC | 59,139 % | 4 / 2 | 0,249024 |
| Multi-actifs sans découpage | 58,472 % | 5 / 4 | 0,248597 |
| Témoin à durée appariée | 58,444 % | 7 / 6 | 0,249513 |
| Coupure résistante à la perte d’une plateforme | **60,583 %** | **9 / 5** | **0,248055** |

Le découpage est devant le témoin de même durée de **2,139 points** (IC mensuel exploratoire 95 % : **+0,301 à +4,355**). Mais le gain contre TWIN (**+2,778 points**) est **compatible avec zéro** (IC **−2,174 à +7,333**). Il ne représente que quatre corrections nettes. Le découpage a aussi le Brier le plus bas du lot. Cinq mois ne suffisent pas à établir un résultat robuste ; 60 % n’est pas confirmé sur la cohorte historique complète ni sur un lot indépendant.

**Candidat gelé sans retouche** : modèle calculé localement, empreinte SHA‑256 `c6af815c860a72763615dcfe84dc884f6a9f7211ccf0da4b8a9381fefaefad9d` ; verrouiller représentation, délai, modèle et seuil. Pour confirmer, il faut un lot indépendant préspécifié et une borne unilatérale par blocs à 95 % ≥60 %, sans modifier la règle après examen. Données 2022–26 toujours fermées. Ne pas compter une autre place aux mêmes dates comme confirmation indépendante.

Copier le [lecteur](../20261212_h1_source_erasure_asset_preflight/check.py) et le [témoin](../20261212_valid_erasure_duration_transfer/check.py) sous `source_input.py` et `duration_input.py` près du script, lancer depuis les historiques `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Le script enregistre le gel local sans publier ses poids ; tests UTC, préfixes et heures de disponibilité réussis. Statistiques dérivées des archives [Binance](https://github.com/binance/binance-public-data) sous CC BY‑NC‑SA 4.0 selon [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours ni prévision par cas publié.

*Rectification éditoriale : le tableau et les résultats étaient corrects ; le texte attribuait à tort le meilleur Brier au témoin momentum.*
