# D1-409 ALIASLEGACY — l’ancien format rend 203 archives comparables

Le champ historique `additive` permet d'ajouter **203 archives** aux 83 de D1-408, sans accepter le moindre écart avec les dates, seuils et probabilités de référence. Trois des 206 archives candidates échouent aux contrôles exacts ; 17 ont toujours des clés manquantes et 101 sont sans fichier à l'emplacement audité. Aucune archive n'a été modifiée.

| Unité comptée | Nombre |
|---|---:|
| Archives compatibles | 286 |
| Bras comparables, modèles et témoins | 1 457 |
| Vecteurs de probabilités distincts à l'octet | 948 |
| Vecteurs distincts arrondis à 12 décimales | 943 |
| Suites de décisions distinctes | 927 |
| Classes de décisions présentes sur plusieurs cycles | 42 |

Deux suites de décisions se retrouvent dans les deux formats, 287 sont propres au format canonique et 638 au format historique. Une même suite se retrouve dans 198 cycles, rappel qu'un bras récurrent n'est pas une nouvelle grammaire. Au moins un bras diffère de TWIN chaque jour. Cela ne prouve pas qu'on puisse choisir le bon bras avant le résultat ; il ne s'agit pas d'une mesure de performance. **TWIN reste à 54,52 %.** Pas de modèle réajusté ni de nouvelle évaluation de score.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/aliaslegacy_d1.py). Une date décalée ou un écart de 10⁻¹⁴ au vecteur TWIN sont refusés sur fixture. Deux agrégats identiques à l'octet ; pas de vecteur publié, réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/aliaslegacy_d1.py daily409/a
```
