# Vote multi-actifs des rangs prix pondérés par volume

**Verdict : aucune amélioration robuste ni attribution à la pondération réelle.** 64 évaluations, 4096 fixtures, 16 SHA, quatre cibles distinctes, trois pairs sans cible. [Protocole](PROTOCOL.md) gelé dans `9b8f1ce521b9dc6c0b945abab5bdd1e7f268173f`, [code](run.py), [agrégats](metrics.json). Proxy volume sur clôture, pas VWAP. 

| Cible | DEV | LAST | COUNT | PRICE-RANK | VOLUME-RANK | ROT | REVERSE | LAG | DIFF |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 51.587 | 51.023 | 53.217 | 53.549 | 53.052 | 53.468 |
| ETH | 2019 | 56.510 | 53.396 | 56.892 | 56.521 | 55.599 | 55.844 | 53.257 | 53.541 |
| XRP | 2019 | 58.100 | 56.689 | 54.367 | 52.836 | 50.679 | 56.327 | 54.374 | 56.697 |
| LTC | 2019 | 53.709 | 53.724 | 53.138 | 53.701 | 53.438 | 55.631 | 53.851 | 53.026 |
| BTC | 2020–21 | 57.362 | 59.011 | 55.609 | 53.388 | 55.778 | 53.976 | 56.351 | 50.329 |
| ETH | 2020–21 | 55.271 | 55.506 | 56.777 | 56.722 | 55.907 | 54.898 | 55.035 | 53.186 |
| XRP | 2020–21 | 56.684 | 57.029 | 55.274 | 55.863 | 56.737 | 55.499 | 55.071 | 55.811 |
| LTC | 2020–21 | 53.245 | 51.533 | 53.964 | 52.631 | 52.730 | 55.246 | 51.980 | 54.301 |

BA en %, TRAIN347/712, DEV365/731. BTC récent VOLUME53,388 vs COUNT59,011,−43 correctes nettes et borne−8,766 pp. PRICE55,609 et LAG56,351 supérieurs sans gain vs COUNT. Le vote VOLUME est différent PRICE/ROT/REVERSE/LAG sur169/120/219/370 origines. ETH PRICE56,777 et VOLUME56,722, chacun +11 correctes nettes vs LAST55,271, bornes−0,799/−1,328 pp; VOLUME vs PRICE borne−2,099 pp. LTC REVERSE55,246 et DIFF54,301 dépassent COUNT51,533 avec bornes descriptives positives, mais vs LAST53,245 bornes−1,279/−1,990 pp. Réallocation réelle du volume n'est pas isolée. Cibles corrélées, périodes réutilisées et bootstrap descriptif. Aucune promotion, TWIN non apparié, réserve fermée.
