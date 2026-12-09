# D1-670 · LEXICALACCENT — transfert de langue, pas de gain de direction

Sur les **mêmes 11 942 transitions H1**, le dictionnaire H2 code à **1,00792 bit/transition**, proche de H1 natif (1,00651) et devant H2 sans succession (1,01187). Le transfert perd 0,00140 bit sur la lecture native, soit 0,14 %. Ce contraste descriptif ne compte pas les lettres comme des observations indépendantes. Les horloges couvrent des durées différentes : huit lettres H2 font 16 h, huit H1 font 8 h.

| Entrée du décodeur J+1 | Exactitude équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Écart transféré H2−H1 | 54,470 % | 0,247936 |
| Écart témoin sans ordre H2 | 54,503 % | 0,247971 |
| Surprise H1 seule | 54,436 % | 0,247957 |
| Marges seules | 54,427 % | 0,247925 |

Sur 1 826 origines pré-2022 (1 706 ajustées), 46 décisions corrigées et 47 dégradées, −0,051 point par rapport à TWIN, IC 95 % par mois [−1,106 ; +1,014] point. Ni le codage des transitions ni le transfert ne donnent ici un signal directionnel établi. Seuil et repli inchangés. Aucun accès aux années réservées. Les deux rejouements sont identiques, y compris les archives privées non publiées ; fixture et test d'invariance au futur inclus, 0,637 s au premier replay CPU.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.lexicalaccent_d1_670 daily670/a
python -m research.token_grammar.lexicalaccent_d1_670 daily670/b
cmp daily670/{a,b}/metrics.json
cmp daily670/{a,b}/private_predictions.npz
```
