# H1-506 MASSGUIDE — le volume passé fixe la coupure de la fenêtre suivante

La coupure est choisie avant la fenêtre, à partir de la médiane en temps du volume des seize heures précédentes. Elle diffère d'une coupe à 8 h dans **82,88 %** des fenêtres et du guide décalé d'un jour dans **84,32 %**. Les deux volumes guides produisent une durée moyenne quasi identique du premier segment : **8,470 h** et **8,471 h** (pas d'appariement exact fenêtre par fenêtre). Le modèle ne voit pas les volumes ; seulement les résumés des segments ainsi choisis.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Coupure guidée par la fenêtre précédente | 55,486 % | 0,245624 | 1 038 |
| Guide décalé d'un jour | 55,501 % | 0,245622 | 1 046 |
| Coupure fixe à 8 h | 55,463 % | 0,245625 | 1 028 |
| Marges seules | 55,455 % | 0,245640 | 995 |

Sur 43 800 origines (43 056 ajustables), écart face à CUT −0,228 point, IC mensuel à 95 % [−0,378 ; −0,085], et face au guide décalé −0,015 point [−0,072 ; +0,041]. Aucune amélioration établie, le Brier plus bas que CUT est aussi obtenu par le témoin. Le prochain symbole n'est pas testé.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/massguide_h1.py). Tests : masse déplacée, repli en absence de volume, coupure invariante après le début du segment. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/massguide_h1.py exotic506/a
```
