# D1 — Triangle spot : couverture suffisante, mais test d’ordre non identifiable

Les trois paires Binance (ETH/USDT, ETH/BTC, BTC/USDT) ont des clôtures communes et retardées sur **330 jours avant 2021 avec embargo**, et **318 jours en 2021**. Le filtre de support sans témoin retardé en donnait respectivement 337 et 326. La jambe ETH/USDT couvre 16 763 heures contre 17 507 sur chacune des autres. Ces chiffres qualifient les archives, pas la réception ni la négociabilité.

| Bras sur 318 jours identiques | Précision équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | **58,181 %** | **0,248978** | 0 |
| Marges triangulaires | 54,383 % | 0,249979 | 32 |
| Différence des médianes de demi-journée | 54,376 % | 0,250195 | 34 |
| Temps des médianes inversé | 54,376 % | 0,250195 | 34 |

**Contrôle d’ordre invalide.** Avec leur moyenne déjà dans les marges, inverser les deux médianes ne fait que changer le signe d’une colonne ; le Ridge apprend le signe contraire et reproduit exactement la même décision. Il ne faut donc pas conclure de l’égalité que l’ordre n’aide jamais. En revanche, ce candidat ne bat ni TWIN ni ses marges sur le lot déclaré. Il faudrait une autre hypothèse avec un témoin qui désapparie le contexte et le trajet, plutôt que réutiliser cette symétrie pour tester l’ordre.

[Protocole](PROTOCOL.md) · garde UTC, empreintes des archives contrôlées par le chargeur officiel du projet, deux replays exacts. Aucun transfert, aucun accès à la réserve.