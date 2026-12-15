# D1 · Le Brent ne dépasse pas TWIN avec sa vraie date de première diffusion

Sur 1 826 jours BTC Bitstamp, disponibilité archivée selon l’[audit ALFRED](../20261215_world_brent_initial_vintage_clock/REPORT.md), deux minuits UTC de garde. Les bras d’origine J−3/J−10 étaient fondés sur des dates d’observation et non utilisables comme simulation temps réel. Pas d’horaire de réception vérifié ; cette version ne reprend ni prix révisé ni date d’observation en guise de date de publication.

| Bras | Précision équilibrée | Brier | Réparées / dégradées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,2477358 | 0 / 0 |
| Âge seul | 54,071 % | 0,2477297 | 27 / 35 |
| Âge + variation du Brent | 54,182 % | 0,2477276 | 28 / 34 |
| Âge retardé sept jours | 53,995 % | 0,2477815 | 40 / 49 |
| Âge + variation, retardés | 54,046 % | 0,2477816 | 41 / 49 |

Couverture avec paire utilisable : 1 800 jours, ou 1 793 avec retard additionnel. La variation ajoute +0,110 point face à l’âge seul (IC95 mensuel [0,000 ; +0,283], deux modifications nettes de décisions), mais l’ensemble reste à **−0,339 point** de TWIN (IC [−1,171 ; +0,466]). Le petit mieux de Brier n’est pas une preuve d’amélioration directionnelle. Test UTC et mutation d’observations non encore disponibles réussis. Ni sélection a posteriori, ni prix ou prévision individuelle publiés.

Rejouer depuis le corpus pré-2022 avec `PYTHONPATH=. python check.py chemin/DCOILBRENTEU_4.zip`, mode CPU mono-thread. Le fichier et TWIN sont vérifiés sur leurs empreintes ; chiffres annuels dans metrics.json. Réserve fermée.
