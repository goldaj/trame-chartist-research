# D1 · Le texte des prévisions H+1 n’améliore pas J+1

1 096 jours 2019–21, 1 094 admissibles (deux replis TWIN), 708 jours TRAIN. Série d’**anciennes probabilités CUT**, sans leurs résultats observés, dernière fin de fenêtre horaire une heure avant l’origine quotidienne. Précision équilibrée sur le même lot complet.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 55,103 % | 0,247491 | — |
| Moyenne et RMS des marges horaires | 53,010 % | 0,247520 | 73 / 95 |
| + profils d’ordre réellement observés | 53,152 % | 0,248184 | 120 / 139 |
| Même modèle complet, champs d’ordre masqués | 53,083 % | 0,247591 | 85 / 106 |
| Champs d’ordre sur permutation fixe | 52,197 % | 0,247953 | 92 / 121 |

Ordre réel −1,952 point vs TWIN, IC mensuel apparié [−4,609 ; +0,603] points. L’ordre bat descriptivement sa permutation de 0,955 point (IC [−1,006 ; +2,932]), n’apporte que +0,069 point par rapport à son ablation fixe (105 corrections, 103 dégradations ; IC [−2,642 ; +2,895]). Le total brut masque le déséquilibre de classe : vs TWIN, 43 corrections pour 69 dégradations sur la classe 0, 77 pour 70 sur la classe 1. Pas de raison de maintenir ce correcteur ou d’en retoucher les seuils sur ce lot. **Cette famille n’ajoute pas de source indépendante de marché** : le texte horaire dérive aussi des bougies BTC.

[Préenregistrement](PROTOCOL.md) · [Code](replay.py). Fixtures d’ordre à marges identiques et modification du futur après le cutoff ; deux sorties identiques. Depuis le cache mono-fil : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python replay.py`. Pas d’accès réserve ni de cas publiés.
