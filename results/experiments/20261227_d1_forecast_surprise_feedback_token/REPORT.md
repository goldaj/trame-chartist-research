# Token de surprise de la prévision précédente J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/4ba0340d344ad47557bf96bb1762026b30b5ca48/results/experiments/20261227_d1_forecast_surprise_feedback_token/PROTOCOL.md), 1087 PRETRAIN 2012–14, 731 TRAIN correctif 2015–16, 1826 TEST 2017–21 ; 2 modèles sources et 7 correctifs, 32 bras/rejeux, 2990 ms. Tests causalité du champ et vérité t+1 modifiée PASS. Surprise = log-loss réalisé du modèle précédent, connu après clôture effective ; aucun score ne se projette dans le futur par erreur.

| TEST | LAST | WORD gelé | ERR | SURPRISE | LAG | LAST-SURPRISE | JOINT | CONF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2017–2017 | 46.597 | 50.806 | 46.597 | 46.597 | 46.597 | 46.597 | 49.240 | 46.877 |
| 2018–2018 | 55.632 | 45.813 | 55.632 | 55.632 | 55.632 | 55.632 | 52.927 | 56.838 |
| 2019–2019 | 51.005 | 55.624 | 51.005 | 51.005 | 51.005 | 51.005 | 49.561 | 50.295 |
| 2020–2021 | 57.362 | 51.715 | 57.362 | 57.362 | 57.362 | 57.362 | 56.032 | 56.963 |

## Interprétation

- ERR, SURPRISE, SURPRISE-LAG et LAST-SURPRISE prennent **exactement les décisions de LAST sur 1 826 origines**. Les tokens eux-mêmes ne sont pas identiques : en 2020/21, surprise WORD et erreur binaire discordent sur 27/731, et surprise vs retard 345/731. Aucun franchissement du seuil appris.
- JOINT (surprises WORD et LAST) 2017 gagne +2,643 pp, borne descriptive +0,861, 32 réparations/14 dommages sur un LAST faible46,597 ; WORD gelé obtient 50,806. Non transporté : JOINT 52,927/49,561/56,032 vs LAST55,632/51,005/57,362 en 2018/19/2020–21. Borne récente −3,577 pp, 42 repairs/44 harms. 
- CONF 2020/21 56,963 %, 102 repairs/88 harms malgré delta BA négatif (classes déséquilibrées), borne −2,810 pp. L'augmentation du nombre de journées correctes n'implique pas amélioration balanced accuracy.
- Le retour de vérité précédent est exploitable temporellement et peut générer un token différent. Mais les champs discrets de surprise choisis a priori ne donnent pas une correction directionnelle stable. Pas de retune sur ce lot, pas de promotion indépendante, TWIN non apparié. Données historiques personnelles, réserve fermée.
