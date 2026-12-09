# D1-763 · NESTEDCONTRAST

**Une enveloppe qui rétrécit alors que son cœur s’élargit ne donne pas un meilleur score établi.** Deux heures consécutives sont comparées selon leur intervalle total minute et selon leur intervalle interquartile. Fermer au premier emboîtement croisé sur les deux bords. La fixture montre que resserrer les extrêmes peut coexister avec l’élargissement des clôtures ordinaires, mais qu’un bord exactement égal ne compte pas. La coupe est irréversible.

**1 826 jours** 2017–21 ; TRAIN court 705 jours, long 1 433 jours avant embargo. **144 jours fermés (7,89 %)** et preuve après 13,01 h en moyenne. L’enveloppe seule ferme 1 808 fois : elle ne corrige donc pas les mêmes jours que le test principal. Le modèle cinq minutes ferme sur 153 jours et ne change que trois choix sur l'ensemble des 1 826 origines.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Enveloppe dedans, cœur dehors, M1 | 144 | 54,529 % | 54,436 % |
| Même règle sur cinq minutes | 153 | 54,690 % | 54,580 % |
| Enveloppe dedans sans contrôle du cœur | 1808 | 53,453 % | 52,834 % |
| Contradiction inverse | 92 | 54,427 % | 54,326 % |

Le modèle principal change **14 décisions**, cède **0,085 point** à TWIN (IC mensuel apparié [−0,518 ; +0,349]). Les deux points nominaux à cinq minutes au-dessus de TWIN ne sont pas un gain établi. Les fragments encore ouverts conservent TWIN. Aucun prix ou résultat individuel publié, aucun ordre, réserve 2022–26 fermée ; or non testé.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/nestedcontrast_d1_763.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/nestedcontrast_d1_763.py <sortie>`.
