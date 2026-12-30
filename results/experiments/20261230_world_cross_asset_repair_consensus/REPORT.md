# WORLD J+1 · Accord hors actif pour les réparations locales

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Préenregistrement `86960b2b4e1e4e3dc80a2ec718035123fcdac7c9`. 16 SHA, 40/40 BA parent reproduites, 128 scores nouveaux, 168 évaluations/rejeux. 256 fixtures exhaustives du gate et 188 contrôles de préfixes. TRAIN 148 origines communes par actif. Deux exécutions identiques (6,400 et 6,303 s ; SHA-256 `03892d8ac99b2e62939335c0d752e6aed4e3f5635125d40ce5e7ca800e7da610` pour la sortie complète de run.py avant ajout des métadonnées de parité).

| Actif / MONITOR | LAST | COUNT natif | COUNT étranger | COUNT accord 3 | BODY natif | BODY étranger | SPAN natif | SPAN étranger |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 49,690 | 50,688 | 53,032 | 52,069 | 51,037 | 49,841 |
| BTC 2020–21 | 57,362 | 57,365 | 57,237 | 55,717 | 59,335 | 58,462 | 57,368 | 58,551 |
| ETH 2019 | 56,510 | 52,652 | 53,632 | 55,571 | 56,363 | 55,462 | 55,961 | 57,392 |
| ETH 2020–21 | 55,271 | 57,356 | 55,614 | 54,468 | 57,164 | 54,358 | 54,705 | 55,187 |
| XRP 2019 | 58,100 | 56,267 | 56,923 | 57,677 | 56,199 | 58,967 | 57,572 | 56,863 |
| XRP 2020–21 | 56,684 | 55,998 | 55,489 | 54,965 | 54,731 | 55,323 | 58,219 | 53,205 |
| LTC 2019 | 53,709 | 54,557 | 54,332 | 54,955 | 53,649 | 53,694 | 52,800 | 53,874 |
| LTC 2020–21 | 53,245 | 51,372 | 51,973 | 50,522 | 52,936 | 53,424 | 51,771 | 52,298 |

**Résultat discriminant :** 24/24 couples représentation-fenêtre BODY/VOL/SPAN n'ont aucune correction admissible sous accord 2 ou 3 étrangers et seuil de support 5 par classe. GATE2 et GATE3 sont identiques dans les huit fenêtres (règles imbriquées, même nombre de changements). Le témoin décalé GATE3-SHIFT ne change aucune décision pour les 32 couples. Le test ne distingue pas la part causée par le support de la part causée par le désaccord des fits, et ce n'est pas une preuve d'absence de signal. Le seuil fige ici un mécanisme presque vide ; ne pas le baisser après observation pour chercher un score.

- BTC 2020–21 COUNT accord : 55,717 % vs LAST 57,362 %, 57 interventions (20 réparations classe 0, 37 dommages classe 1), borne de gain −3,276 pp LAST, −2,749 pp COUNT natif. Le filtre nuit malgré l'accord.
- BODY natif déjà connu : 59,335 %, 50 changements, borne absolue 56,348 %, gain LAST +0,161 pp. L'accord annule les 50 corrections et ramène exactement à LAST. En 2019, le gain natif n'était pas établi.
- SPAN étranger BTC récent : 58,551 %, borne absolue 55,955 %, 65 réparations et 61 dommages, borne gain −1,446 pp LAST, −0,633 COUNT, −0,906 natif. 2019 : 49,841 %. ETH VOL étranger 2019 : 59,038 %, mais borne −1,060 LAST et 55,492 récent. Pas de transport démontré.

0/128 bornes positives LAST, 0/128 LAST+COUNT, 0/128 BA nominales ou bornes absolues ≥60 %. Aucun retuning ni promotion ; pas de nouvelle information temporelle ajoutée. Les quatre marchés sont liés, et 148 jours n'offrent pas 4 × 148 observations indépendantes. Les 40 scores parents sont des rejeux, non découvertes. Réserve fermée. Aucun prix, prévision individuelle, poids ou PnL publié.
