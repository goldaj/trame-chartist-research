# J+1 — Le bras or/compensation ne se redresse pas sous un petit choc de change

[Protocole](PROTOCOL.md) 5bdbd03. Rejeu du [pilote](../20261212_d1_gold_inflation_compensation/REPORT.md), présent script et précontrôle UTC ; 350 jours, mêmes coefficients et seuil. Borne déterministe du stress : logit affine en rendement or à ΔC fixe, écrêtage et expit monotones. L'oracle peut choisir les perturbations individuellement et voit la vérité : ce n'est pas une stratégie.

| Stress | Décisions basculables | Pire BA | Meilleure BA |
|---|---:|---:|---:|
| ±2 pb | 1 | 52,369 % | 52,647 % |
| ±5 pb | 2 | 52,369 % | 52,925 % |
| ±10 pb | 3 | 52,369 % | 53,203 % |
| ±50 pb | 37 | 47,239 % | 57,794 % |

TWIN 56,356 %, bras inchangé 52,647 %. Le scénario ±10 pb peut ajouter au plus 0,556 point et reste loin de TWIN ; le scénario plus large laisse une grande amplitude de résultats sans atteindre 60 %, même avec l'oracle. Ce n'est pas une mesure de la fréquence des déviations USDt, ni une correction réalisable : utiliser le [proxy agrégé](../20261212_world_usdtusd_community_reference/REPORT.md) seulement avec ses horloges, pas en tant que mesure synchrone. Réserve fermée ; agrégats Binance pour recherche non commerciale [CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md).
