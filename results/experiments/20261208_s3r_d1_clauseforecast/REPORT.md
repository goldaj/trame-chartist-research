# D1-413 CLAUSEFORECAST — le premier mot n’aide pas à prévoir le jour suivant

Le symbole auxiliaire est le signe du premier mot confirmé de la fenêtre homologue suivante, ou le symbole neutre si non confirmé. Sur **1 826 jours**, les trois fréquences sont 391 négatives (21,41 %), 884 neutres (48,41 %) et 551 positives (30,18 %).

| Entrée | Symbole exact | Direction équilibrée |
|---|---:|---:|
| Symbole majoritaire en entraînement / TWIN | 48,412 % | 54,521 % |
| Grammaire ECHOQUORUM | 48,028 % | 52,334 % |
| Mèches décalées dans la fenêtre | 47,974 % | 53,868 % |
| Marges seules | 47,974 % | 53,563 % |

La tête auxiliaire change 78 réponses par rapport à la majorité, sans gain de symbole. La colonne direction réplique la variante principale D1-410 sur la même cohorte et ajoute un nouveau témoin décalé ; IC mensuel de la différence contre TWIN [−3,956 ; −0,581] points. Les deux colonnes n'ont ni la même cible ni la même métrique. Le prochain symbole est observé seulement pour former l'étiquette : changer les bougies du lendemain le modifie sur fixture sans changer l'entrée de l'origine.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/clauseforecast_d1.py). Deux exécutions identiques à l'octet pour agrégats et vecteurs directionnels locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/clauseforecast_d1.py daily413/a
```
