# H1-492 INTERVALPOSET — les plages se recouvrent, sans gain de direction

Sur 43 800 origines Bitstamp H+1 (2017–21), 43 056 ajustables, **64,08 %** des paires n'ont pas d'ordre de prix strict par leurs plages, contre 0,034 % avec les clôtures ponctuelles. La représentation change dans toutes les fenêtres par rapport aux clôtures et dans 99,11 % par rapport à la permutation. Celle-ci conserve exactement le nombre d'arêtes absentes, mais pas les parcours chronologiques.

| Variante | Exactitude équilibrée | Brier | Décisions changées vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Intervalles chronologiques | 55,495 % | 0,245633 | 1 005 |
| Clôtures ponctuelles | 55,521 % | 0,245629 | 988 |
| Intervalles permutés | 55,513 % | 0,245620 | 993 |
| Marges seules | 55,482 % | 0,245626 | 969 |

Contre CUT : −0,219 point, IC mensuel apparié à 95 % [−0,357 ; −0,082]. Contre les clôtures : −0,026 point [−0,091 ; +0,037]. Contre la permutation : −0,018 point [−0,076 ; +0,038]. La séparation stricte des plages change la forme sans améliorer le transfert à la direction. Le score de prochain symbole n'est pas mesuré par cette tête directionnelle. G1/G2/CX96 restent les repères historiques S3-R ; ils n'ont pas été réajustés pour ce test local contre CUT.

[Protocole avant exécution](PROTOCOL.md), [paramètres et empreintes](metrics.json), [code](../../../research/token_grammar/intervalposet_h1.py). Le test artificiel sépare les clôtures identiques à plages larges des intervalles ponctuels ; un changement des données futures ne change pas le token passé. Deux exécutions, agrégats et prévisions locales identiques octet pour octet. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/intervalposet_h1.py exotic492/a
```
