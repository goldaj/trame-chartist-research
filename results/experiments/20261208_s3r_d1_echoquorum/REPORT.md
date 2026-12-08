# D1-410 ECHOQUORUM — un mot clos par deux confirmations voisines

Un signe de corps ouvre le mot ; des mèches orientées de la même façon sur deux heures adjacentes le ferment, sinon il attend la cinquième bougie. Au moment du pronostic, le fragment inachevé reste ouvert et ne révèle pas sa durée finale. Sur 1 826 jours Bitstamp (2017–21 ; 1 706 ajustables), la règle produit 3,30 mots fermés par fenêtre, contre 3,37 sans adjacence et 3,00 à cadence fixe. 82,59 % des fenêtres gardent un fragment en cours ; les résumés diffèrent du témoin souple sur 54,98 % d'entre elles.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Deux confirmations adjacentes | 52,334 % | 0,248081 | 231 |
| Deux confirmations quelconques | 53,182 % | 0,247925 | 212 |
| Clôture fixe | 53,004 % | 0,247901 | 279 |
| Marges seules | 53,563 % | 0,247793 | 205 |

Écart vs TWIN −2,186 points, IC mensuel à 95 % [−3,956 ; −0,581]. Écart vs témoin sans adjacence −0,847 point [−1,797 ; +0,113]. La règle change le découpage mais n'améliore pas la direction dans cet essai. La prévision du prochain symbole n'est pas testée.

[Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [code](../../../research/token_grammar/echoquorum_d1.py). Deux motifs aux mêmes histogrammes séparent les confirmations voisines et non voisines ; la modification future ne change pas les signes en entrée. Deux exécutions identiques à l'octet pour agrégats et archives privées. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/echoquorum_d1.py daily410/a
```
