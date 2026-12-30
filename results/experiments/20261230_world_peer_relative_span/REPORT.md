# WORLD J+1 · Amplitude relative des pairs

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Préenregistrement `9111374a4f7953b4bea8b5eed6de7bae60703166` avant calcul. 16 fichiers SHA-256 vérifiés, 776/776 BA parent reproduites (10⁻¹²), 64 nouveaux scores, 840 scores/rejeux. Deux reprises exactes (19.756 et 20.686 s, SHA-256 agrégat complet `c8e9292a514524123835a4c79e00fc1e5e827ca67302de6bd844dc668ae836fc`), 6666 nouvelles fixtures et 188 préfixes.

| Actif / MONITOR | LAST | COUNT | Rang amplitude | Rotation | Retard 7 | Rang percentile propre | Rotation | Retard 7 | Compte élevé | Joint élevé-signe |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 51,037 | 51,336 | 48,760 | 50,173 | 50,422 | 49,874 | 52,021 | 52,652 |
| BTC 2020–21 | 57,362 | 57,365 | 57,368 | 57,920 | 57,000 | 56,164 | 58,245 | 55,465 | 54,702 | 54,518 |
| ETH 2019 | 56,510 | 52,652 | 55,961 | 54,463 | 54,845 | 56,157 | 56,480 | 53,630 | 58,234 | 58,048 |
| ETH 2020–21 | 55,271 | 57,356 | 54,705 | 57,481 | 55,865 | 56,156 | 56,253 | 55,975 | 54,871 | 55,672 |
| XRP 2019 | 58,100 | 56,267 | 57,572 | 55,807 | 57,715 | 55,882 | 56,546 | 57,986 | 52,232 | 54,299 |
| XRP 2020–21 | 56,684 | 55,998 | 58,219 | 56,292 | 54,568 | 53,661 | 55,222 | 53,307 | 51,163 | 51,700 |
| LTC 2019 | 53,709 | 54,557 | 52,800 | 54,189 | 51,456 | 53,408 | 54,212 | 56,667 | 52,620 | 52,350 |
| LTC 2020–21 | 53,245 | 51,372 | 51,771 | 53,569 | 52,403 | 50,343 | 51,195 | 53,988 | 51,559 | 51,467 |

### Points discriminants des contrôles

- BTC 2020–21 : SPAN-RANK 57,368 % contre LAST 57,362 %, borne gain −2,296 pp ; rotation 57,920 % et retard 57,000 %. Le percentile propre réel donne 56,164 %, rotation 58,245 %. La pondération simultanée ne démontre pas de gain, et la rotation est même nominalement meilleure.
- XRP 2020–21 : SPAN-RANK 58,219 %, borne absolue 55,206 %. Les gains appariés dépassent COUNT (+0,797 pp de borne), BODY (+1,863), VOL (+0,588), WICK (+0,396), rotation (+0,196) et retard (+1,734), **mais pas LAST** (−0,518). En 2019, 57,572 % et borne −3,257 pp contre LAST ; absence de transport. Ne pas sélectionner XRP comme résultat validé.
- Aucun alias exact de décision LAST sur 64 lignes ; un code différent ne suffit pas à démontrer une prévision supérieure. Les comparaisons de rotation et de retard sont appariées pour les six bras pondérés ; les deux derniers bras ont seulement des comparaisons complémentaires.

0/64 bornes positives LAST, 0/64 LAST et COUNT, 0/64 BA nominales ≥60 %, 0/64 bornes absolues ≥60 %. Aucune promotion ni retuning. Les 4 actifs et 2 fenêtres sont des diagnostics liés, non 8 validations indépendantes. La réserve n'est pas ouverte ; aucun calcul de PnL, aucune opération financière.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP2018-21> <LTC2018-21>`. Entrées épinglées ; aucune donnée brute, prédiction individuelle ni poids publiés.
