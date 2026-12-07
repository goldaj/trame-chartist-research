# D1-204 — LANDMARK : le séjour au-delà des seuils améliore une ancienne grammaire, pas TWIN

Pour chaque seuil et côté, le token compte combien de temps la courbe reste au-delà du niveau après l'avoir franchi, et la longueur du premier séjour continu. Les seuils sont déterminés avant l'ouverture à partir des journées précédentes.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| LANDMARK | 53,3340 % | 0,247705 | 108 |
| Marqueurs FIRSTPASS à deux seuils | 52,3084 % | 0,247938 | 229 |
| Rendements décalés | 53,1052 % | 0,247879 | 70 |

−1,187 point vs TWIN, IC95 % apparié [−2,116 ; −0,259] points ; 1/5 années devant TWIN. Meilleur point brut que le témoin FIRSTPASS, mais son IC apparié traverse zéro ; pas de supériorité établie sur ce témoin. Brier très légèrement meilleur, direction en retrait. Le témoin à deux seuils est recalculé dans ce protocole et n'est pas le bras principal historique D1-38.

1 826 clôtures 2017–21 ; fixture séparant des chemins identiques pour FIRSTPASS, échelle, trou, futur, deux exécutions identiques. Protocole `50210f9769b35d3fbdb61ecd7abdf9e2848c9bad`. Code `research/s3r_d1/landmark_d1_204.py` ; `python -m research.s3r_d1.landmark_d1_204 --out daily204`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
