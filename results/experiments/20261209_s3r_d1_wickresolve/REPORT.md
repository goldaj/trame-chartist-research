# D1-805 · WICKRESOLVE

**Résoudre un ordre ambigu des extrêmes ne donne pas de gain de direction.** Quand une bougie couvre deux seuils mais finit entre eux, OHLC ne révèle pas le dernier côté atteint. Le mot retient la première résolution par une bougie ultérieure qui couvre un seul côté et clôture dans la bande. Un résolveur clôturant à l’extérieur supprime l’épisode dans la variante principale, sans émettre. Le côté désigne un franchissement par l’enveloppe OHLC, pas un prix effectivement négocié exactement au seuil ni un parcours de ticks.

| Variante | Jours d’émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, résolution en bande | 353 | 53,555 % | 53,504 % |
| M5, même définition | 468 | 54,495 % | 53,563 % |
| M1, résolution aussi hors bande | 722 | 53,690 % | 53,936 % |
| M1, contact intérieur sans ambiguïté préalable | 1 685 | 53,665 % | 54,241 % |
| TWIN gelé | repli, 1 826 jours | 54,521 % | 54,521 % |

Le TRAIN M1 principal passe de 49 à 93 fermetures, sans hausse de score. La règle ferme 19,3 % des jours en M1, 25,6 % en M5. La grossière agrégation change la fréquence des doubles franchissements ; M1 et M5 ne ferment ensemble que 166 jours. Sur ceux-là, M1 long 48,558 %, M5 long 49,301 %, TWIN 54,633 %. Sur tout le lot, 104 décisions M1 long changées et delta −1,016 point (IC95 % par mois [−2,253 ; +0,226]), Brier 0,248322 vs 0,247736. Aucun avantage établi à préserver uniquement les résolutions qui se terminent dans la bande.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/wickresolve_d1_805.py) · [Agrégats et empreintes](metrics.json). Deux répliques identiques à l’octet ; vérifications de résolution intérieure/extérieure et d’absence d’information du suffixe. Réserve 2022–26 fermée. Commande depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/wickresolve_d1_805.py /tmp/trame-wickresolve
```
