# J+1 — Transfert des retours aux niveaux de référence

60 évaluations (10 bras × 6 fenêtres) et deux replays identiques, entrée FNV-1a 64 8bc16902c74ab2e0, 256 mots / 70 fermés / 28 signatures, 152 balances différentes au renversement, 117 préfixes. 3 632 origines éligibles, aucune réserve. BA en % :

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 46.932 | 46.597 | 55.632 | 48.995 | 57.362 |
| COUNT8 | 55.274 | 54.954 | 49.180 | 51.347 | 50.239 | 52.992 |
| ORIGIN-VISITS | 51.151 | 48.251 | 49.088 | 52.990 | 52.436 | 51.205 |
| END-VISITS | 46.552 | 47.976 | 48.611 | 47.340 | 56.557 | 52.863 |
| ORIGIN-LEAVE | 52.768 | 49.194 | 48.337 | 45.727 | 52.371 | 54.237 |
| END-LEAVE | 50.986 | 46.868 | 47.872 | 49.739 | 49.234 | 48.474 |
| VISIT-BALANCE | 51.058 | 49.432 | 52.821 | 55.911 | 46.585 | 51.377 |
| BALANCE-REV | 51.058 | 49.432 | 52.821 | 55.911 | 46.585 | 51.377 |
| RETURN-COUNT | 59.014 | 52.830 | 48.688 | 50.530 | 51.869 | 52.392 |
| RETURN-ROUTER | 47.914 | 48.819 | 46.552 | 54.309 | 48.180 | 56.265 |

**Deux gains locaux appariés, aucun transport.** RETURN-COUNT 2015 donne 59,014 % (145 réparations/92 dégradations vs LAST44,059, bornes +8,964 / +1,878 / +2,992 pp vs LAST/COUNT8/BALANCE-REV) mais perd contre COUNT8 en 2016 et 2018. END-VISITS 2019 56,557 % contre LAST48,995 et COUNT8 50,239 (89R61D et bornes +1,456/+2,311/+4,625 pp contre les trois témoins), mais récent 52,863 %, 161R181D, borne −8,244 pp vs LAST57,362. Ce sont des comparaisons exploratoires multiples, pas une validation. VISIT-BALANCE = BALANCE-REV à toutes les origines (relabel bijectif), contrairement à une chronologie réellement distincte. En 2020–21, routeur actif sur 209/731, seulement 32 changements (13R19D) et 56,265 % vs 57,362 %, borne −2,443. Aucun des bras nouveaux ne transporte un gain contre tous les témoins. Préserver le négatif H1 et J1 ; pas de retune, pas de promotion. TWIN56,317% est historique non apparié.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Mesures](metrics.json)
