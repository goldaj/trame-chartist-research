# VALID : le gain de Brier concerne des décisions déjà stables

Brier brut : score quadratique des probabilités, plus bas = mieux. Décomposition du **gain** (Brier du repère moins celui du contraste), en millionièmes, à seuil gelé :

| Cohorte | Décisions inchangées | Basculements bénéfiques | Basculements nuisibles | Total |
|---|---:|---:|---:|---:|
| H+1 actif, 35 040 h | +33,95 (34 661) | +15,36 (159) | −23,53 (220) | +25,78 |
| J+1, 1 826 j | +630,12 (1 403) | +3 603,58 (201) | −3 860,37 (222) | +373,34 |

Dans les deux cas, le gain Brier net s'explique par les **décisions inchangées** ; les basculements font perdre à la fois du Brier et des décisions directionnelles. H+1 : rappel hausses −0,163 point, autres −0,186 ; part de hausses prédites inchangée à l'arrondi (50,99 → 51,00 %). J+1 : rappel hausses +1,017 point, autres −3,677 ; part de hausses prédites 46,39 → 48,63 %. Il ne s'agit pas de la même dérive aux deux horizons. Distance médiane initiale au prior, basculés vs stables : 0,131 vs 5,213 points H+1 et 1,148 vs 2,443 J+1.

Ne pas retenir un candidat directionnel parce que le Brier seul a baissé. Ce constat est descriptif, ne prouve pas une amélioration de calibration et ne prescrit aucun nouveau seuil. Aucun réglage ni accès réserve. Code : passer en arguments les deux `check.py` publiés des [inversions H+1](../20261212_h1_signed_order_inversion/) et [J+1](../20261212_d1_signed_order_inversion/) depuis la racine du bac, avec les mêmes helpers, empreintes et limites que les tests parents. L'instrumentation ajoute uniquement le calcul rétrospectif des agrégats.

```
94fcb1db4cebba28aa074ffd8e3a94d9201cd5ace87051aa4217ad9cf3c58334  check.py
f5f6b20983e6da1c626e725517dbe62efb930d7fe0fe0eca3ca00e2ad86ead5f  check.py
e3212ab087e32ae589154c8b07e2dbf87921fd10c5e7b897c12ba4a06e9a5c29  order_helper.py
```
