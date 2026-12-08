# D1-418 NECKLEX — le repli couvre plus de mots, sans améliorer la direction

La table hiérarchique essaie le mot exact, puis son groupe de rotations. **165 des 176 mots inédits (93,75 %)** trouvent une classe déjà observée dans l'entraînement avant la prévision. Il reste 11 cas sans exemple à l'un ou l'autre niveau. Comparaison sur les mêmes 1 826 jours et 1 706 ajustables de D1-417.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Table hiérarchique avec repli | 52,522 % | 0,249606 | 472 |
| Table par classe seule | 52,488 % | 0,248693 | 417 |
| Table par mot exact seul | 51,860 % | 0,248655 | 313 |
| Ridge par classe (D1-417) | 53,021 % | 0,247957 | 286 |
| Marges sans table | 52,707 % | 0,247774 | 188 |

Le repli fait +0,662 point sur la table exacte, IC mensuel à 95 % [−0,887 ; +2,315], sans gain établi. Il donne un Brier plus mauvais que les autres bras. Trouver un parent connu n'est pas la même chose qu'estimer correctement le signe. Pas de score du prochain symbole.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/necklex_d1.py). Le premier test d'égalité stricte du repli a détecté un arrondi dû à la multiplication puis division par 24 ; le cas de repli retourne maintenant directement l'estimation de la classe, comme le prévoit le protocole. Tests de causalité et de mutation hors entraînement. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/necklex_d1.py daily418/a
```
