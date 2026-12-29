# Changement de structure des transitions de signes J+1

Préenregistré avant calcul ([protocole](PROTOCOL.md), commit 42781bc036a2aeca875232880379d7e296f1632b). 1 024 fixtures/2 048 préfixes, 352 différences DET/PERSIST, identité du déterminant contrôlée. Deux sorties identiques, 48 évaluations.

| DEV | TRAIN | N | LAST | COUNT8 | DET | PERSIST | MARG | TV | JOINT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1057 | 365 | 44,059 % | 56,571 % | 46,224 % | 43,809 % | 49,025 % | 43,727 % | 47,633 % | 49,710 % |
| 2016 | 1422 | 366 | 46,932 % | 55,256 % | 47,454 % | 51,804 % | 50,714 % | 52,985 % | 49,057 % | 48,159 % |
| 2017 | 1788 | 365 | 46,597 % | 49,180 % | 48,013 % | 49,083 % | 52,894 % | 45,491 % | 52,342 % | 50,498 % |
| 2018 | 2153 | 365 | 44,368 % | 50,620 % | 42,671 % | 48,785 % | 45,797 % | 45,486 % | 44,664 % | 50,688 % |
| 2019 | 2518 | 365 | 51,005 % | 50,506 % | 51,005 % | 49,809 % | 48,400 % | 50,158 % | 50,158 % | 48,280 % |
| 2020–2021 | 2883 | 731 | 57,362 % | 53,069 % | 57,362 % | 53,296 % | 53,433 % | 57,362 % | 50,636 % | 48,522 % |

## Conclusions

- La variation du déterminant n'est pas exactement la variation des persistances ; 71/731 discordances récentes, 389 vs MARG, 107 vs LAG. La structure de la table est donc distincte. Mais toutes les cellules nominales sont couvertes en TRAIN et DET comme TV reproduisent exactement les décisions LAST en 2020–21 (57,362 %). DET exact LAST aussi en 2019.
- 2015 LAG 49,710 % vs LAST 44,059 % (borne +1,616 pp) mais vs COUNT8 −12,378 pp. 2018 LAG 50,688 % vs LAST44,368 (borne +1,371 pp), vs COUNT8 −3,356 pp. PERSIST 48,785 % borne +0,233 vs LAST mais −6,717 vs COUNT8. Aucune valeur ajoutée robuste propre à DET.
- Récent JOINT 50,636 % vs LAST 57,362 % : 166 réparations/209 nuisances, borne −10,922 pp. LAG 48,522 %. Ajouter la variation des marges ne résout pas la stagnation. DET bat plusieurs témoins faibles car il ne modifie pas LAST, pas parce que la nouvelle grammaire apprend une correction.
- Pas de transport, pas de 60 % confirmé ; analyse exploratoire, réserve 2022–26 fermée. Comparer à l'ablation sur mêmes origines et distinguer un changement de code d'un changement de décision.

[Code](run.js) · [Agrégats](metrics.json), sans cours, décisions par date ou modèles publiés.
