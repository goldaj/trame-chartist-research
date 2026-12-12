# J+1 : le relais ouvert ne donne pas de gain directionnel établi

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Grammaire du relais](../20261212_gram_three_market_risk_relay/REPORT.md). **494 jours d'ajustement et 748 jours de suivi**. Le modèle lit l'état après le deuxième leader, sans savoir si un troisième apparaîtra ; 169 états ouverts sur le suivi. Marchés VIX/GVZ et OVX (USO/WTI, pas Brent), une édition par séance.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,403 % | 0,246366 | – |
| Calibration seule | 55,403 % | 0,246241 | 0 / 0 |
| Majorité de hausses au même instant | 54,101 % | 0,246045 | 15 / 24 |
| Relais ouvert sans baisse exigée | 54,483 % | 0,246900 | 61 / 58 |
| Relais ouvert strict | **55,788 %** | 0,244542 | 77 / 72 |

Gain brut **+0,384 point**, IC mensuel **[−2,786 ; +3,633]** ; pas de bénéfice directionnel établi. Se limiter aux 48 frontières fermées permettrait de corriger, au mieux, 23 erreurs sur 1 826 jours : plafond oracle **55,775 %**, contre **54,521 %** TWIN sur cette cohorte pleine. Ce plafond ne s'applique pas au champ ouvert. Aucune réserve ni valeur source ou prédiction individuelle publiée.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_risk_relay_open/check.py results/experiments/20261212_gram_three_market_risk_relay/check.py PRÉFIXE_CBOE`.