# D1 · Le repli BTC améliore la couverture, pas la certitude sur ETH

Protocole préalable 5dd651acdb6d054b034b38f16434f6e1ae862dee. 174 dates TRAIN inchangées, calendrier complet 183 origines juillet–décembre 2021 avant le calcul. BTC disponible 183/183 et BTC+ETH 180/183. Toute fermeture des bougies vérifiée avec marge avant l'origine; le bras « première semaine » retire des bougies ETH, pas des dates cibles, et bascule ensuite sur BTC. Les 180 dates communes se réfèrent au flux de couverture maximale dans tous les bras.

| Bras | 183 dates | 180 dates communes | Décisions différentes vs chaîne complète |
|---|---:|---:|---:|
| TWIN | 54,809 % | 55,183 % | 74 |
| BTC seul, sinon TWIN | 58,158 % | 57,929 % | 55 |
| BTC+ETH, sinon TWIN | 57,231 % | 57,595 % | 1 |
| BTC+ETH, sinon BTC, sinon TWIN | 57,799 % | 57,595 % | 0 |
| Même chaîne, panne réelle de la couverture de juillet simulée | 58,852 % | 58,659 % | 12 |
| Même chaîne, première semaine coupée chaque mois | 57,715 % | 57,496 % | 20 |

Le repli BTC sur les trois dates sans ETH répare une direction de plus que TWIN. Sur l’ensemble, le BTC seul reste meilleur que la chaîne complète. Les intervalles mensuels appariés restent compatibles avec zéro (chaîne complète vs TWIN [−2,604 ; +8,629] points ; panne juillet [−1,526 ; +9,341]). Ne pas profiter ex post d’une panne en désactivant le flux pour des dates qui ont dégradé le passé. C’est un replay de cohorte connue, pas une confirmation ni l'accès à la réserve.
