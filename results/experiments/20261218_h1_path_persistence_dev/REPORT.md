# BTC H+1 — persistance des excursions, sans gain sur 2019

[Protocole](PROTOCOL.md) fixé au commit `ae9f8f4aabc24ce285ecfe98f28db9d8fede72fa` avant accès aux résultats. Ajustement sur 17 517 heures en 2017–18, score de développement sur les 8 760 heures de 2019, tous les labels reconstruits aux clôtures. Pas de score de cette variante en 2020/21, réserve 2022–26 fermée.

| Bras | Balanced accuracy | Réparations / dégradations | Borne inf. 95 %, pp vs CUT |
|---|---:|---:|---:|
| CUT | 57,282 % | — | — |
| Socle sans persistance | 56,978 % | 323 / 335 | −0,731 |
| Persistance du chemin réel | 56,887 % | 371 / 391 | −0,861 |
| Persistance après permutation des incréments | 56,724 % | 267 / 304 | −0,902 |

La persistance réelle bat son témoin permuté (+0,163 point), mais reste derrière le socle (−0,091 point) et CUT (−0,395 point). **Aucun gain confirmé, aucune promotion.** Inversion du signe et de l'ordre traitées en fixture ; il s'agit d'une géométrie des creux et sommets, pas d'une prédiction de plusieurs bougies.

[Code](run.py), [métriques](metrics.json), deux exécutions byte-identiques. Le correcteur réutilise la trace de développement CUT et ne la réévalue pas indépendamment. SHA-256 du code : `08b9d8689a165684118dec2f016bfaec382f3950d69b6874176a6affca552284`, métriques : `d5315989b856d6b3efdcea6dae8dd42c11c4df6245c21a62322c920fcc59470d`. Données individuelles non republiées.
