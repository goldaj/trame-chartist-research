# D1-408 ALIASARCHIVE — plusieurs bras, parfois les mêmes décisions

Sur 407 cycles parcourus, **83 archives** satisfont les règles strictes de compatibilité : mêmes 1 826 dates, même seuil local et même vecteur TWIN que D1-407, étiquettes identiques si stockées. 101 cycles n'ont pas d'archive au chemin retenu, ce qui inclut des diagnostics sans ajustement ; 223 archives existent mais n'ont pas toutes les clés requises. Elles ne sont ni déclarées incompatibles ni comptées comme des variantes nouvelles.

| Unité comptée | Nombre |
|---|---:|
| Bras admissibles | 326 |
| Vecteurs de probabilités distincts à l'octet | 295 |
| Vecteurs distincts après arrondi à 12 décimales | 293 |
| Suites de décisions distinctes | 289 |
| Classes de décisions présentes dans plusieurs cycles | 19 |

La classe la plus partagée apparaît dans neuf cycles. Deux bras obtiennent exactement les décisions de TWIN avec d'autres probabilités. **1 345 jours sur 1 826 (73,66 %)** ont au moins un bras en désaccord, avec une médiane de huit bras bruts en désaccord par jour. Cela mesure les possibilités de désaccord après coup, pas la capacité à choisir correctement à l'avance. Les bras incluent des témoins, comportent des alias et ne désignent pas 326 grammaires indépendantes. Pas de nouvel ajustement, pas de nouveau score ni de changement de repère (TWIN 54,52 %). Pour élargir l'audit, inventorier les clés des anciennes archives et geler une règle de normalisation par format avant de les inclure.

[Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [code](../../../research/token_grammar/aliasarchive_d1.py). Tests : probabilités différentes pour une décision identique et quasi-égalité de probabilités de part et d'autre du seuil. Deux lectures donnent le même agrégat à l'octet. Fichiers d'entrée et vecteurs privés, réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/aliasarchive_d1.py daily408/a
```
