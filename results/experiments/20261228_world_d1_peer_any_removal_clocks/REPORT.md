# Horloges intercalées de fragilité à tout retrait — monde J+1

**Verdict : pas de gain robuste.** 64 évaluations, 46875 fixtures, 281250 préfixes, 16 SHA, 32 scores LAST/COUNT/MAX/FIX4 du lot précédent reproduits exactement. [Protocole](PROTOCOL.md) gelé dans `beb882b6ba4ece7310e982ebaa1d2153844ba960`, [code](run.py), [agrégats](metrics.json). Cibles séparées, trois pairs, TRAIN346/711 jours.

| Cible | DEV | LAST | COUNT | ANY | MAX | FIX4 | RESIDUAL | FRESH | LAG-FRESH |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 51.223 | 50.159 | 50.706 | 51.473 | 52.753 | 55.295 |
| ETH | 2019 | 56.510 | 53.396 | 51.915 | 52.758 | 51.466 | 52.032 | 46.752 | 53.923 |
| XRP | 2019 | 58.100 | 56.689 | 57.474 | 56.478 | 55.370 | 53.311 | 52.451 | 52.858 |
| LTC | 2019 | 53.709 | 53.724 | 56.426 | 56.434 | 53.889 | 55.578 | 49.107 | 54.797 |
| BTC | 2020–21 | 57.362 | 59.011 | 55.070 | 56.200 | 56.927 | 55.254 | 51.304 | 52.539 |
| ETH | 2020–21 | 55.271 | 55.506 | 56.308 | 54.539 | 54.027 | 55.879 | 52.784 | 55.229 |
| XRP | 2020–21 | 56.684 | 57.029 | 56.418 | 55.151 | 55.130 | 54.038 | 55.975 | 54.784 |
| LTC | 2020–21 | 53.245 | 51.533 | 53.492 | 53.726 | 52.214 | 52.073 | 49.903 | 52.734 |

BA en %, supports communs. BTC 2020/21 : ANY640 fermetures pairs (562 déclenchées), MAX598/502, FIX4 546. ANY≠MAX198/731 votes, ANY≠RESIDUAL637/731; score ANY55,070 vs MAX56,200 et COUNT59,011, −30 correctes nettes et borne −7,578 pp vs COUNT. Le résidu55,254 et la fraîcheur51,304 n'améliorent pas. 

ETH ANY56,308 vs COUNT55,506 (+6 nettes, borne −0,973) et LAST55,271 (+11 nettes, borne −0,891) ; 2019 ANY51,915 vs LAST56,510. LTC ANY53,492 vs COUNT51,533 (+15 nettes, borne+0,123 pp), mais vs LAST53,245 **zéro gain brut**, 50 réparations/50 dommages et borne−1,884 pp. Classe0 gagne 16, classe1 perd 16. Ce n'est pas une amélioration robuste du repère fort. Cohortes réutilisées, actifs liés, bootstrap descriptif. Aucune réserve ni promotion; TWIN non apparié.
