# D1-201 — QUADSHIFT : déficit et contrôle algébriquement redondant

Sur quatre fenêtres de six heures, QUADSHIFT compare les produits des espacements de quatre log-prix et retient la direction normalisée du déplacement.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| QUADSHIFT | 51,9268 % | 0,248139 | 265 |
| Inflexion linéaire | 52,7664 % | 0,248458 | 295 |
| Interversion b/c | 51,9268 % | 0,248139 | 265 |

Écart −2,594 points vs TWIN, IC95 % apparié [−4,290 ; −0,912] points ; une année sur cinq devant TWIN. En plus du résultat négatif, le témoin b/c est **algébriquement redondant** : l'interversion échange A et B, donc retourne seulement le signe du champ, ce qu'une ridge symétrique peut annuler. Les prédictions sont bit à bit identiques, ce n'est pas une réplication. Une permutation de positions différente, réellement non équivalente, serait nécessaire pour un prochain protocole ; ici pas de raison de le poursuivre.

1 826 clôtures 2017–21 ; tests d'échelle, trou, futur et ordre différent ; deux relectures identiques, aucun ordre, téléchargement ou réserve. Protocole `9721462334ed175897abe0798270cfe4660bb8ea`. Code `research/s3r_d1/quadshift_d1_201.py` ; `python -m research.s3r_d1.quadshift_d1_201 --out daily201`. [Métriques](metrics.json).
