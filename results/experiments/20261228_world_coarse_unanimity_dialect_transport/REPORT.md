# Monde J+1 — dialecte d'unanimité transféré hors actif

[Protocole](PROTOCOL.md) épinglé à 4d495cd3e8e29197a6036d6ef1c8c949e5361997. 16 SHA, 16 807 fixtures (6 000 distinctions robuste/coarse) comme le pilote. Relecture native 32/32 BA à 10⁻¹⁴ près, dont 8/8 COUNT et 8/8 UNANIMITY. TRAIN 330/695 jours par actif, EX 990/2085 lignes hors actif, EX-MATCH 330/695 lignes (rotation préfixée des donneurs). Tous les tests sur 365/731 origines communes par cible, bootstrap 30 jours. L'EX n'utilise pas ses labels d'entraînement cible ; il peut utiliser les signes contemporains de cette cible comme pair des actifs donneurs, ce n'est pas une validation entièrement indépendante du marché et les lignes alignées par date sont corrélées.

| Cible | DEV | Native COUNT | Native UNAN | EX COUNT | EX UNAN | MATCH COUNT | MATCH UNAN | Borne MATCH UNAN vs MATCH COUNT (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.968 | 52.102 | 49.690 | 49.125 | 49.857 | 49.991 | -1.281 |
| BTC | 2020 | 59.011 | 60.524 | 56.461 | 57.096 | 56.461 | 58.045 | 0.656 |
| ETH | 2019 | 53.396 | 55.922 | 53.532 | 55.365 | 54.473 | 55.746 | -0.203 |
| ETH | 2020 | 55.506 | 56.612 | 57.025 | 57.246 | 54.994 | 55.588 | -0.191 |
| XRP | 2019 | 56.689 | 57.941 | 57.345 | 55.845 | 57.051 | 56.388 | -2.299 |
| XRP | 2020 | 57.029 | 56.342 | 57.591 | 57.017 | 56.051 | 56.917 | -0.306 |
| LTC | 2019 | 54.332 | 54.392 | 53.311 | 52.500 | 54.730 | 53.994 | -2.780 |
| LTC | 2020 | 51.533 | 51.663 | 53.656 | 53.943 | 51.123 | 52.135 | -0.021 |

BA en %. **BTC 2020/21** : le 60,524 % natif est reproduit ; EX UNAN 57,096 %, MATCH UNAN 58,045 %. MATCH améliore sa propre COUNT de +1.584 pp (borne +0.656, 15 réparations/2 dégradations) mais reste sous NATIVE COUNT 59,011 %, borne -4.115 pp. En 2019, MATCH UNAN 49,991 % ne valide pas cette correction. ETH 2020/21 : MATCH OWN 57,357 %, borne +1,130 pp vs sa COUNT mais pas unanimité. LTC EX UNAN 53,943 % dépasse la COUNT native (borne +0,606 pp), tout comme sa propre EX COUNT 53,656 % (borne +0,702 vs native), sans gain incrémental établi pour EX UNAN par rapport à EX COUNT. Ces résultats suggèrent un effet de mutualisation de la tête, pas un dialecte universel validé ; le seuil absolu n'est pas transporté. Aucun score à 60 % confirmé en validation indépendante. Aucune promotion, réserve fermée, aucun prix ou décision individuelle publié.

96 évaluations, 32 replays et 64 ajustements hors actif. [Agrégats](metrics.json) · [Code](run.py), quatre actifs natifs 2018–21, fournir six répertoires déjà épinglés dans le même ordre que le pilote source. Aucun téléchargement automatique.
