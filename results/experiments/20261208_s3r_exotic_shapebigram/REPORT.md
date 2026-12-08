# H1-507 SHAPEBIGRAM — prévoir un symbole ne suffit pas à prévoir le signe

Quatre lettres codent « corps dominant » ou « déséquilibre de mèches dominant », dans les deux sens. Les transitions des seize heures closes alimentent deux têtes séparées. Sur **43 800 origines** (43 056 ajustables), la classe la plus fréquente est le corps positif, 14 672 cas ; les trois autres comptent 13 476, 6 734 et 8 918 cas. Le repère du prochain symbole choisit la majorité connue de chaque mois d'entraînement, jamais celle du mois testé.

| Variante | Prochain symbole, exactitude brute | Direction H+1, exactitude équilibrée |
|---|---:|---:|
| Symbole majoritaire d'entraînement / CUT | 33,363 % | 55,714 % |
| Transitions dans l'ordre réel | 35,050 % | 55,470 % |
| Transitions après permutation | 35,053 % | 55,477 % |
| Fréquences de lettres seules | 35,046 % | 55,510 % |

Le contexte ajoute **1,69 point** au repère de symbole, mais ni l'ordre réel ni les transitions n’expliquent cet écart : elles font pratiquement comme les fréquences seules et les transitions permutées. Pour le signe BTC, écart face à CUT −0,244 point, IC mensuel à 95 % [−0,363 ; −0,120]. Les deux colonnes n'ont ni la même cible ni la même métrique.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/shapebigram_h1.py). Tests : l'ordre change les transitions à marges égales ; modifier la prochaine bougie change la lettre cible et pas le token d'origine. Deux exécutions identiques à l'octet pour agrégats et vecteurs directionnels locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/shapebigram_h1.py exotic507/a
```
