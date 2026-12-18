# BTC H+1 — le seuil mobile détériore CUT

[Protocole](PROTOCOL.md) figé avant calcul au commit `a4c948bd996d1d9f4c40e581d6a8c0de8c678d84`. Calibrage de référence sur 8 760 heures en 2019, MONITOR sur 17 520 heures en 2020/21 à mêmes cibles, chacune relue aux clôtures de minute. La prédiction est faite avant d'observer son résultat. La fixture remplace tous les labels de test après une origine et vérifie que les décisions jusqu'à cette origine restent identiques. La réserve 2022–26 est fermée.

| Règle | Balanced accuracy | 2020 | 2021 | Corrections / erreurs introduites | Borne inf. 95 %, points vs CUT |
|---|---:|---:|---:|---:|---:|
| CUT et seuil fixe appris (zéro) | 55,308 % | 56,830 % | 53,807 % | — | — |
| Seuil recalculé après clôture | 54,662 % | 56,098 % | 53,239 % | 527 / 646 | −0,951 |
| Retour de vérité retardé de 24 h | 54,825 % | 56,217 % | 53,446 % | 527 / 617 | −0,784 |

Le seuil mobile perd **0,646 point** et baisse les deux années. Il choisit un seuil différent de zéro sur 6 283 origines, mais ne change effectivement que 1 173 décisions. Le retour immédiat ne fait pas mieux que le retard : ici, la fenêtre courte amène davantage de mauvaises bascules. Cela n'exclut pas d'autres apprentissages après clôture, seulement cette recalibration préspécifiée. **Pas de promotion ni relance de ses seuils sur MONITOR.**

[Code](run.py) et [métriques](metrics.json), deux exécutions identiques octet pour octet. Lancement `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine> <trace-CUT-npz>`. SHA-256 code : `0147d0d2dde42b32a36ba1c064fb928f4dd5bb87e271786dd2294e09994aa831`, métriques : `ee0c3e8dc5e1245c44126670ff580f0717ddfb1e6df3de88aef1e1b7a216e244`. Aucun prix ou score individuel republié.
