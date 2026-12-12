# H1 — Ni la largeur on-chain ni le ratio ne battent CUT

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 4 416 heures cibles BTC/USD de juillet à décembre 2021, toutes couvertes sous l'hypothèse prudente de 48 heures après fin du jour observé UTC. Ce sont **185 éditions réseau**, pas 4 416 mesures différentes. TRAIN 3 455 heures, 144 éditions à masse égale. [Export épinglé](../20261212_h1_chain_breadth_source/REPORT.md), sans premier millésime d'époque : **rétrospectif seulement**.

| Ajout à CUT | BA | Δ BA vs CUT (IC95 % par mois) | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Aucun | 54,950 % | — | 0,247815 | — |
| Adresses actives | 54,856 % | −0,094 [−0,210 ; +0,022] pt | 0,247787 | 13 / 17 |
| Transactions | 54,717 % | −0,232 [−0,392 ; −0,015] pt | 0,247871 | 17 / 27 |
| Ratio adresses/transactions | 54,654 % | −0,296 [−0,565 ; −0,047] pt | 0,247950 | 19 / 32 |
| Ratio décalé de sept jours supplémentaires | 54,881 % | −0,068 [−0,185 ; +0,043] pt | 0,247831 | 5 / 8 |
| Calendrier seul | 54,904 % | −0,045 [−0,251 ; +0,180] pt | 0,247808 | 14 / 16 |

Les deux champs de ratio n’apportent rien de démontré au-delà du calendrier et leur version retardée est meilleure en point central. Le signe décrit par la [qualification source](../20261212_h1_chain_breadth_source/REPORT.md) est une différence structurale, pas une correction directionnelle. Six blocs seulement et horloge non prouvée : ne pas généraliser à d'autres années. Rien à retenir ni réajuster sur ce semestre. [J+1](../20261212_d1_chain_breadth_calendar/REPORT.md) est une cible distincte, pas une observation indépendante des mêmes dates.

Rejeu depuis la racine des entrées gelées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py EXPORT.json`. Empreintes CUT et Community, échéances et dénominateurs contrôlés. Aucun prix, cas individuel ni accès à la réserve.