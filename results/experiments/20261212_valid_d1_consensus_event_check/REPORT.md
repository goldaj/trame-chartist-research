# VALID · 29 décisions effectivement différentes, pas 540 preuves

Contrôle descriptif sans ajustement : [pilotage juillet–décembre 2021](../20261212_d1_three_signal_router/REPORT.md), [retrait d'un mois](../20261212_valid_d1_three_signal_blocks/REPORT.md) et [contre-épreuve 2020](../20261212_d1_three_signal_transfer2020/REPORT.md). Les deux lots totalisent 540 origines disjointes, mais le vote change seulement 29 décisions.

| Lot | Corrigées | Nouvelles erreurs | Test de signe unilatéral* |
|---|---:|---:|---:|
| 2021 | 8 | 4 | 0,194 |
| 2020 | 7 | 10 | 0,834 |
| Total brut | 15 | 14 | 0,500 |

*Symétrie et indépendance hypothétiques des décisions modifiées. Ce calcul ne teste pas la précision équilibrée et n'ajuste pas la dépendance temporelle. Le Fisher bilatéral de la table 2×2 donne 0,264 sous l'hypothèse conditionnelle correspondante : l'échec du transfert ne prouve pas une rupture de régime. Le petit intervalle mensuel observé en 2021 ne peut donc pas, seul, justifier une promotion. Le jugement scientifique repose aussi sur le sens inversé de l'écart de précision équilibrée sur les 357 jours 2020.

```python
from math import comb
from fractions import Fraction as F
def tail(n, k):
    return F(sum(comb(n, i) for i in range(k, n+1)), 2**n)
for n, k in ((12, 8), (17, 7), (29, 15)):
    print(float(tail(n, k)))
h = [F(comb(15, i)*comb(14, 12-i), comb(29, 12)) for i in range(13)]
print(float(sum(x for x in h if x <= h[8])))
```

Pas de nouvelle lecture de courbe ni de réserve, pas de réentraînement et pas de variante créée. Ne pas utiliser 2020 pour régler le vote puis l'appeler validation.
