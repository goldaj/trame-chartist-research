# J+1 · Sans l’intercept, DVOL ne prédit plus toujours une baisse, mais ne bat pas TWIN

Sur les **mêmes 56 jours** du premier pilote, 28 hausses ont été observées. Les standardisations, coefficients du signal et seuil de décision proviennent du gel antérieur : seule la taille de l’intercept appliqué change.

| Bras | Hausses prédites | Précision directionnelle équilibrée | Brier ↓ |
|---|---:|---:|---:|
| TWIN | 30 | **57,14 %** | 0,251809 |
| Fusion DVOL + spot, intercept entier | 0 | 50,00 % | 0,248858 |
| Fusion, demi-intercept | 8 | 50,00 % | 0,246871 |
| Fusion sans intercept | 35 | 55,36 % | 0,248676 |
| Volatilité réalisée seule, sans intercept | 31 | 55,36 % | 0,249061 |
| DVOL seul, sans intercept | 29 | 51,79 % | 0,251932 |
| Fusion retardée, sans intercept | 31 | 51,79 % | 0,249541 |
| Fusion forcée à garder les décisions TWIN | 30 | 57,14 % | **0,243556** |

La fusion centrée fait **5 corrections et 6 torts** : −1,79 point, IC par semaines **[−11,67 ; +8,97]**. Elle ne dépasse pas le spot en direction. Retirer l’intercept explique donc le retour aux deux classes, pas l’existence d’un signal exploitable. L’option contrainte améliore les probabilités sur ce petit lot, mais ses décisions sont exactement celles de TWIN par construction ; le même contrôle spot donne déjà une Brier de 0,244673.

Le score du bras complet reproduit le parent, la mutation des labels de test ne change pas les probabilités, et le précontrôle UTC passe. C’est une ablation sur un lot **déjà étudié**, pas une confirmation ; ne pas choisir la variante selon ce tableau. Réception historique non attestée et réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py panel_dvol.json`.
