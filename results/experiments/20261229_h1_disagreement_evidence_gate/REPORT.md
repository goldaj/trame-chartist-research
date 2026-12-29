# H+1 — Transfert du routeur de preuve sur désaccords

**Résultat négatif : aucun routeur de preuve n'active un autre expert.** 22 évaluations, deux replays identiques SHA-256 b161fed9b29e399fb35e01f43eff28d9c6a43e18751ab536b5e88c8b8d1e177f. 16 archives SHA-256, 376 préfixes, 10 fixtures synthétiques, 48 invariances de labels. 4 323 TRAIN, 4 416 amorçage du routeur, 1 443 + 1 443 DEV indépendamment réamorcées.

| Bras | Août–sept. BA % | Activations / flips vs LAST | Nov.–déc. BA % | Activations / flips vs LAST |
|---|---:|---|---:|---|
| LAST | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| COUNT8 | 55.381 | 1443 / 6 | 56.764 | 1443 / 4 |
| CLOSELOCATION | 55.099 | 1443 / 0 | 56.902 | 1443 / 0 |
| ROLL90-PAIR | 55.171 | 373 / 1 | 56.834 | 21 / 1 |
| CUSUM3-COUNT | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| CUSUM10-COUNT | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| CUSUM3-CLOSE | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| CUSUM10-CLOSE | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| CUSUM3-BOTH | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| CUSUM10-BOTH | 55.099 | 0 / 0 | 56.902 | 0 / 0 |
| CUSUM10-BOTH-D1 | 55.099 | 0 / 0 | 56.902 | 0 / 0 |

CLOSELOCATION reproduit LAST sur les deux fenêtres. COUNT8 ne change que six puis quatre décisions. Sans désaccord utile, la preuve ne peut pas apprendre par simple multiplication du nombre de signaux : tous les sept bras CUSUM (seuil3/10, délai) restent inactifs et reproduisent LAST55,099/56,902 %. ROLL90 sélectionne d'autres experts 373/21 fois mais ne change qu'une décision par fenêtre (1R0D puis0R1D), BA55,171/56,834. Les bornes contre les témoins ne sont pas strictement positives. Aucun retuning des seuils. Les facteurs CUSUM ne constituent pas une garantie statistique, ni les activations des nouvelles prédictions. Le résultat motive des experts non redondants plutôt que des routes plus compliquées. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)
