# J+1 · réparations préquentielles ancrées sur COUNT

**Le menu de corrections comporte un oracle supérieur à 60 % dans les huit fenêtres, mais le filtre causal ne l'exploite pas de manière convaincante.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/ab294cd281fab61481e29db15c96d27150366739/results/experiments/20261228_world_d1_prequential_count_repair/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA,3 124 fixtures,88 évaluations causales et16 oracles, deux exécutions identiques SHA256 46a3e42e34e0e4bf3a714d3929bcba7824e0899883e5ecb4433d739942188011. Chaque label est inséré seulement après la prévision correspondante, dès résolution. Aucun recalcul de prévision, aucune réserve.

| Bras BTC | 2019 BA | 2020–21 BA | Δ réponses nettes vs COUNT fixe 2020–21 |
|---|---:|---:|---:|
| LAST-FIX | 51,005 | 57,362 | -10 |
| COUNT-FIX | 51,968 | 59,011 | 0 |
| COUNT-ONLINE | 50,855 | 58,637 | -2 |
| EXCLUSIVE-FIX | 53,049 | 57,610 | -9 |
| EXCLUSIVE-ONLINE | 51,935 | 57,135 | -12 |
| SIGN-FIX | 51,968 | 59,011 | 0 |
| TYPE-FIX | 50,954 | 58,220 | -10 |
| JOINT-FIX | 51,968 | 57,377 | -13 |
| SIGN-ONLINE | 51,470 | 58,257 | -6 |
| TYPE-ONLINE | 49,608 | 57,843 | -5 |
| JOINT-ONLINE | 51,420 | 57,990 | -5 |
| ORACLE-FIX | 62,356 | 69,521 | 78 |
| ORACLE-ONLINE | 61,525 | 68,896 | 74 |

BTC COUNT-FIX reste exactement à 59,011 %, même support que le lot COUNT antérieur. COUNT-ONLINE 58,637 %, 8 décisions changées, −2 réponses nettes. À l'instantané 2020, 695 labels passés et 133 occasions de réparation déjà observées. Les gates fixes/online ne battent pas COUNT fixe ou l'apprentissage simple. EXCLUSIVE-FIX aurait proposé 165 changements dont 78 bons et 87 mauvais. **Oracle-FIX 69,521 %** (+78 exact, aucune dégradation), mais il ne connaît la justesse qu'après observation de la réponse. Voilà un menu plus intéressant qu'un oracle de seule émission, et non une prévision à 69 %.

| Actif / fenêtre | LAST fixe | COUNT fixe | COUNT online | Oracle candidat fixe |
|---|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,968 | 50,855 | 62,356 |
| BTC 2020–21 | 57,362 | 59,011 | 58,637 | 69,521 |
| ETH 2019 | 56,510 | 53,396 | 53,914 | 64,143 |
| ETH 2020–21 | 55,271 | 55,506 | 57,316 | 65,413 |
| XRP 2019 | 58,100 | 56,689 | 56,501 | 68,582 |
| XRP 2020–21 | 56,684 | 57,029 | 56,502 | 66,962 |
| LTC 2019 | 53,709 | 54,332 | 52,177 | 64,520 |
| LTC 2020–21 | 53,245 | 51,533 | 52,418 | 63,342 |

ETH 2020/21 : COUNT-ONLINE 57,316 % contre fixe 55,506 %, +11 réponses et borne +0,391 pp, mais pas de transfert clair en 2019 ; aucun gate supérieur au COUNT online. LTC et XRP ne valident pas la sélection. Aucun modèle causal n'atteint 60 % ; l'apprentissage en continu est donc bien exécuté, mais il n'est pas encore le signal manquant. Les prochains essais doivent améliorer la discrimination entre corrections et dommages sans sacrifier le choix de l'orientation de départ. Pas de nouvel ajustement des bandes ou du support sur ces dates.
