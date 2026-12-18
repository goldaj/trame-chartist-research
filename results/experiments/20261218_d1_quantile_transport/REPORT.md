# BTC J+1 — la déformation de la distribution horaire ne gagne pas

[Protocole](PROTOCOL.md) enregistré avant le calcul (`294a11ec65078562ca90f21d3c4583f8ba498e9c`). 1 084 jours d'ajustement à origines communes (huit jours d'initialisation retirés par le recul de huit jours) et mêmes 731 jours MONITOR 2020/21. Cibles vérifiées aux clôtures de minute, réserve 2022–26 fermée.

| Bras | Balanced accuracy | 2020 | 2021 | Corrections / erreurs introduites | Borne inf. 95 %, points vs TWIN |
|---|---:|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — | — |
| Socle des quantiles du dernier jour | 48,034 % | 45,993 % | 49,941 % | 100 / 147 | −11,004 |
| Variation depuis le jour précédent | 47,332 % | 44,657 % | 50,155 % | 114 / 166 | −12,284 |
| Variation depuis le témoin reculé de 7 jours de plus | 51,135 % | 48,850 % | 53,553 % | 137 / 164 | −8,638 |

Le transport immédiat perd **8,985 points contre TWIN**, et **3,803 contre le comparateur de même jour de semaine**. Le socle lui-même est insuffisant. **Pas de promotion ni recherche de nouveaux quantiles sur ce lot.** La comparaison ne permet pas de rejeter l'ensemble des descripteurs de régime.

[Code](run.py), [métriques](metrics.json), deux exécutions identiques octet pour octet. Commande `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine> <trace-TWIN-npz>`. SHA-256 code : `cbb53fdf57009aea8336cce2a87c935cf7009420ee62860acfdb795381a48b69`, métriques : `d6d5791a3e9f097daf31cca1f566db3bdfc7b57e82e29bef44ec22e1230b604a`. Pas de prix ni de prédictions individuelles republiés.
