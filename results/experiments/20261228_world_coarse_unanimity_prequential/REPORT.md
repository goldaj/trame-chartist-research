# Monde J+1 — apprentissage après réponse réelle

[Protocole](PROTOCOL.md) épinglé à 7cc45d6ca9d90033cdc86acf177918fcf33e150f. Les codes de la grammaire ne changent pas ; seuls les comptes conditionnels sont actualisés après révélation de la cible. 16 SHA, 16 807 fixtures coarse, 768 contrôles de causalité sur étiquettes futures, 1 200 recomptages de cohortes exacts. 32/32 BA native COUNT/OWN/PEER/UNANIMITY reproduites à l'identique, 8/8 LAST, 32/32 premières probabilités identiques dans les trois modes. 120 évaluations, 40 replays et 80 nouvelles.

| Cible | DEV | LAST fixe | COUNT fixe | UNAN fixe | COUNT cumul | UNAN cumul | COUNT roll | UNAN roll |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 52.102 | 50.855 | 50.772 | 51.536 | 52.234 |
| BTC | 2020 | 57.362 | 59.011 | 60.524 | 58.637 | 59.623 | 58.869 | 58.891 |
| ETH | 2019 | 56.510 | 53.396 | 55.922 | 53.914 | 55.090 | 54.697 | 55.148 |
| ETH | 2020 | 55.271 | 55.506 | 56.612 | 57.316 | 57.468 | 56.129 | 57.704 |
| XRP | 2019 | 58.100 | 56.689 | 57.941 | 56.501 | 56.833 | 57.278 | 57.609 |
| XRP | 2020 | 56.684 | 57.029 | 56.342 | 56.502 | 56.906 | 56.752 | 58.072 |
| LTC | 2019 | 53.709 | 54.332 | 54.392 | 52.177 | 53.311 | 54.167 | 53.956 |
| LTC | 2020 | 53.245 | 51.533 | 51.663 | 52.418 | 52.089 | 53.239 | 52.980 |

BA en %. **BTC 2020/21** : le point gelé 60,524 % se reproduit. CUMUL UNAN 59.623 et ROLL UNAN 58.891. CUMUL perd 0.901 pp contre UNAN gelée (8 réparations et 14 dégradations, borne −2,098 pp). Il améliore son LAST de +2.261 pp (40R/22H, borne +0,493 pp), mais face à sa propre COUNT la borne est −0,409 pp, malgré +0,987 pp nominal. ROLL UNAN modifie 59 décisions par rapport à UNAN gelée (23R/36H). Les modes en ligne retirent le dépassement de 60 et n'offrent pas une preuve d'amélioration de l'unanimité.

ETH 2020/21 CUMUL COUNT améliore COUNT gelée (borne +0,438 pp) et LAST correspondant (+0,276 pp) ; l'unanimité n'ajoute pas de gain robuste. XRP ROLL UNAN 58,072 % contre ROLL COUNT56,752, borne +0,197 pp mais sous la barre et sans borne positive contre LAST. Pas de transport 2019. Aucune sélection de mode sur DEV déjà vus, aucune réserve ni promotion. Ces pilotes testent une procédure de rétroaction, non la possibilité de reproduire un rendement financier. [Agrégats](metrics.json) · [Code](run.py), six répertoires natifs déjà disponibles, aucune acquisition ni prix/poids/prédictions individuelles publiés.
