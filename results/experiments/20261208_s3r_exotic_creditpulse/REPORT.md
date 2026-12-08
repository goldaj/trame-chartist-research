# H1-479 CREDITPULSE — réaction de 48 heures aux chiffres du crédit
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/creditpulse_h1.py) · [Agrégats](metrics.json)

Contrairement au [régime D1](../20261208_s3r_d1_creditstate/REPORT.md), ce test ne laisse agir l'annonce que 48 heures après la borne issue du PDF. 18 éditions étaient qualifiées selon le protocole ; 768 heures étaient admissibles et **384 heures de 8 éditions** ont effectivement reçu une correction. Le reste des 43 800 origines conserve CUT.

| Bras | Exactitude équilibrée totale | Sur les 384 heures | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Variation du crédit connue | 55,707 % | 52,620 % | 7 |
| Variation précédente | 55,714 % | 53,391 % | 4 |
| Ancienneté seule | 55,712 % | 53,120 % | 5 |
| CUT | 55,714 % | 53,391 % | 0 |

Écart global vs CUT −0,0068 point, IC 95 % indicatif par épisodes [−0,0191 ; +0,0043] point. Sur le sous-ensemble ajusté, les scores sont purement descriptifs : il n'y a que huit annonces. Une baisse nominale du Brier n'est pas propre à la variation connue. Aucun gain directionnel, pas de nouveau modèle de référence, réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/creditpulse_h1.py exotic479/a`, avec les dix agrégats d'audit listés dans `metrics.json` et les fonctions pondérées de D1-394. Deux répétitions exactes ; SHA-256 agrégat `61245313d7cffa368fc83af2af3557d71c5075610185910da6b0e07790767863`, archive privée `65ae45510bdde0d70ff88cf14a5ca5751acd02f05cd3be476ce4a726455357d8`.
