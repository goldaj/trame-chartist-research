# D1-344 · CLOCKRACE : le prix et le volume déclenchent la fermeture

Les six premières heures calibrent deux horloges. Sur les seize suivantes, un fragment se termine dès que ses variations de prix ou son volume atteignent leurs budgets, avec garde de deux heures près de l'origine. Sur 1 706 jours ajustables, **1 837** fragments ferment sur le prix seul, **4 231** sur le volume seul, **3 021** simultanément, **81** expirent sans toucher un seuil. La durée moyenne est 2,75 h, contre 2,69 h pour le volume permuté et 4 h en coupe fixe. 1 104 origines présentent un fragment encore ouvert, encodé sans durée finale.

| Bras (1 826 jours) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Marges seules | 52,987 % | 0,247883 |
| Coupe fixe | 52,368 % | 0,248128 |
| Course, volume permuté | 52,792 % | 0,247572 |
| Course réelle prix/volume | 53,817 % | 0,248045 |

La course réelle fait **+1,449 point** contre la coupe fixe (IC mensuel [−0,114 ; +2,974]) et **+1,025 pt** contre la course avec volume permuté (IC [−0,642 ; +2,716]). Elle perd **0,703 point** face à TWIN. La permutation conserve l’inventaire et la cadence moyenne approchée mais pas les types de fermeture. Les différences de prévision ne sont pas établies ; le Brier du témoin permuté est nominalement meilleur.

Fixtures : fermeture par les deux horloges séparément et ensemble, expiration, garde causale et échelle. Deux replays identiques octet pour octet. [Code](../../../research/token_grammar/clockrace_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Réserve fermée.