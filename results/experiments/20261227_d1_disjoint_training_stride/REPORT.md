# Échantillons TRAIN non chevauchants J+1

[Protocole](PROTOCOL.md) gelé au commit b1ac0f72a8699fcee31a7b7544600b61fdcd9a27. 72 ajustements, fixtures PASS : phases espacées de neuf rendements, support égal et strictement antérieur. BA en %.

| TRAIN | 2019 LAST | BAG | WORD | 2020/21 LAST | BAG | WORD |
|---|---:|---:|---:|---:|---:|---:|
| FULL | 51.005 | 53.794 | 56.640 | 57.362 | 50.398 | 49.830 |
| CONTIG | 51.005 | 49.608 | 50.594 | 42.638 | 48.791 | 48.387 |
| RANDOM | 51.005 | 50.769 | 49.724 | 42.638 | 50.032 | 48.032 |
| PHASE0 | 51.005 | 49.163 | 50.221 | 57.362 | 49.094 | 47.624 |
| PHASE1 | 48.995 | 52.778 | 55.412 | 42.638 | 49.083 | 48.345 |
| PHASE2 | 51.005 | 49.639 | 47.978 | 57.362 | 48.967 | 50.318 |
| PHASE3 | 48.995 | 49.627 | 50.687 | 42.638 | 49.348 | 48.571 |
| PHASE4 | 51.005 | 50.060 | 49.590 | 57.362 | 52.070 | 51.519 |
| PHASE5 | 48.995 | 52.762 | 55.723 | 57.362 | 48.985 | 49.530 |
| PHASE6 | 48.995 | 53.794 | 50.421 | 42.638 | 50.398 | 51.074 |
| PHASE7 | 51.005 | 51.455 | 48.044 | 57.362 | 50.398 | 49.561 |
| PHASE8 | 51.005 | 53.481 | 49.373 | 57.362 | 48.791 | 49.006 |

2019 N283 par phase, 4/9 phases inversent LAST vs FULL. 2020/21 N323, **3/9 phases inversent intégralement LAST de57,362 à42,638 %**, les six autres mêmes décisions que FULL. CONTIG et RANDOM même N inversent aussi LAST en 2020/21. WORD des phases 47,624–51,519 % récemment ; aucun bras ne dépasse LAST-FULL avec borne positive. Les rendements des mots TRAIN stride9 ne se recouvrent plus, mais les labels et prix restent temporellement dépendants, et sélection/quantité/composition varient. Ne pas interpréter neuf phases comme neuf tests indépendants, ni choisir après résultat quelles phases sont bonnes. [Agrégats par classe](metrics.json), [code](run.js), source historique épinglée, aucune réserve ni promotion.
