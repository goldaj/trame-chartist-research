# Plafond de réparations du menu TRAIN H+1

[Protocole](PROTOCOL.md) gelé au commit 6364dcdfa0e6911f473ccd3a2c880d1668ec6084. **42/42 scores reproduits exactement** et support identique du lot [TRAIN apparié](../../../results/experiments/20261227_h1_matched_training_quarters/REPORT.md), 21 fits et 42 rejeux de diagnostic, pas de nouveau fit marché recensé. Oracle connaît la réponse, donc non causal.

| Menu | Oracle août–sept 2019 | Oracle nov–déc 2019 |
|---|---:|---:|
| FULL | 78.095 % | 79.751 % |
| Q1 | 83.883 % | 85.198 % |
| Q2 | 79.990 % | 81.400 % |
| Q3 | 82.951 % | 85.326 % |
| Q4 | 80.532 % | 82.999 % |
| MIX | 80.931 % | 82.256 % |
| RANDOM | 80.345 % | 81.465 % |
| ALL-LAST | 54.903 % | 57.119 % |
| ALL-BAG | 85.490 % | 88.676 % |
| ALL-WORD | 97.053 % | 96.558 % |
| ALL21 | 99.032 % | 98.895 % |

**Résultat important pour l'idée oracle d'abord :** sur 1455 heures par fenêtre, 21 experts représentent seulement 11 et 10 signatures distinctes. Oracle de tous les menus atteint **99,032 % et 98,895 %** ; restent 14 et 16 erreurs LAST non réparables. FULL3 atteint 78,095/79,751 %, ALL-WORD 97,053/96,558 %. ALL-LAST est exactement LAST, aucune marge supplémentaire. Pour atteindre 60 % il faudrait au minimum 72 et 42 réparations parfaites (classe la moins nombreuse servie prioritairement), soit seulement une fraction des 643 et 608 erreurs LAST réparables ; cela ne dit rien sur la possibilité de repérer ces réparations à l'origine. Le plafond proche de 100 % est obtenu même à partir de modèles WORD isolément médiocres : la complémentarité existe, **pas encore le sélecteur causal**. Le choisir ex post serait une fuite. Mesurer ensuite la détectabilité par des variables réellement connues et sur des périodes antérieures au test, sans sélectionner la composition du menu selon ces résultats. [Agrégats](metrics.json), [code](run.py) avec métriques du lot source en cinquième argument, aucun prix/cas/poids publié. Réserve fermée, pas de promotion.
