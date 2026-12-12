# J+1 — Le ratio adresses/transactions ne fait pas mieux que le calendrier seul

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Toutes les 184 clôtures cibles BTC/USD de juillet à décembre 2021 sont conservées et couvertes après la garde supposée de 48 heures après la fin du jour observé. 143 jours admissibles dans TRAIN, après la chauffe commune. Source [Coin Metrics qualifiée](../20261212_h1_chain_breadth_source/REPORT.md), deux séries dans un export rétrospectif dont les premiers millésimes [n'ont pas été retrouvés](../20261212_h1_chain_breadth_vintage/REPORT.md). **Exploratoire, pas point-en-temps confirmé.**

| Ajout à TWIN | BA | Δ BA vs TWIN (IC95 % par mois) | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Aucun | 54,477 % | — | 0,250320 | — |
| Adresses actives | 54,370 % | −0,106 [−1,538 ; +1,430] pt | 0,249713 | 7 / 7 |
| Transactions | 55,423 % | +0,946 [−1,844 ; +4,137] pt | 0,249978 | 9 / 7 |
| Ratio adresses/transactions | 53,879 % | −0,597 [−4,316 ; +3,535] pt | 0,250326 | 6 / 7 |
| Ratio, retard supplémentaire de sept jours | 52,407 % | −2,070 [−5,680 ; +1,178] pts | 0,250896 | 11 / 15 |
| Jour de semaine seul | 53,950 % | −0,526 [−4,020 ; +3,338] pt | 0,250005 | 5 / 6 |

L'adresse active n'est pas une personne. Le ratio, à niveau de données identique, n'explique pas mieux la direction que les comptes nus ou le calendrier. Le bras transactions est le seul au-dessus de TWIN en point central, sur **deux corrections nettes** et six blocs ; pas de gain établi, rien à promouvoir. Pour chercher des données réellement différentes, préférer une reconstruction de métriques de chaîne définies explicitement avec confirmation, sans prétendre reproduire ces comptes actifs.

Rejouer depuis la racine des entrées gelées avec le [module TWIN](../20261212_valid_twin_reference_replay/REPORT.md) en `twin_input.py`, `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py EXPORT.json`. Empreintes, dates pré‑2022, jointure causale sous la garde et BA TWIN de 1 826 jours reproduites. Aucune réserve ni publication par date.