# Quorum monde des fermetures prix/volume signé

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/5f610eb3844960767d5eb0ee0e0b8abaa138c530/results/experiments/20261228_world_d1_peer_volume_discordance_closures/PROTOCOL.md). 16 archives natives SHA256 contrôlées, aucun téléchargement. 32 768 fixtures du parser, 163 840 préfixes, 384 permutations de quorum. 64 ajustements/rejeux, supports communs 354 TRAIN/365 DEV et 719 TRAIN/731 DEV.

| Actif cible / fenêtre | LAST | COUNT | CLOSE | DISCORD | JOINT | FIXED | UNIT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,968 % | 50,491 % | 52,832 % | 50,871 % | 51,638 % | 48,863 % | 49,578 % |
| ETH 2019 | 56,510 % | 53,396 % | 51,171 % | 54,443 % | 53,060 % | 52,494 % | 50,026 % | 56,911 % |
| XRP 2019 | 58,100 % | 56,689 % | 55,226 % | 59,811 % | 55,965 % | 55,830 % | 55,897 % | 55,354 % |
| LTC 2019 | 53,709 % | 53,724 % | 51,261 % | 53,544 % | 50,578 % | 52,980 % | 50,751 % | 56,149 % |
| BTC 2020–21 | 57,362 % | 59,011 % | 58,857 % | 57,191 % | 56,250 % | 56,320 % | 54,145 % | 52,267 % |
| ETH 2020–21 | 55,271 % | 55,506 % | 54,401 % | 54,815 % | 55,285 % | 56,168 % | 52,631 % | 57,344 % |
| XRP 2020–21 | 56,684 % | 57,538 % | 57,736 % | 54,501 % | 55,691 % | 55,882 % | 51,996 % | 52,523 % |
| LTC 2020–21 | 53,245 % | 51,533 % | 53,208 % | 53,099 % | 52,422 % | 52,943 % | 49,144 % | 48,595 % |

**BTC récent :** COUNT 59,011 %, CLOSE 58,857 %, deux bonnes réponses nettes perdues, borne comparative −1,933 point. JOINT 56,250 %, 21 bonnes réponses nettes perdues contre COUNT. 408 occurrences de fermeture chez les trois pairs (pas 408 jours distincts), contre 549 FIXED, 332 UNIT, 479 LAG ; JOINT diffère de FIXED dans 657/731 origines. Aucun gain transporté. XRP DISCORD frôle 60 % en 2019 (59,811 %, borne vs LAST négative), mais 54,501 % ensuite contre COUNT57,538 %. ETH LAG améliore COUNT localement en 2019 mais pas LAST avec borne positive ; récent 57,344 % contre 55,506 %, borne négative. Ne pas sélectionner après les tests. 

Le volume signé est un proxy, pas un flux agressif ; pas de mélange des volumes natifs entre actifs. Les frontières sont différentes, pas preuve de valeur prédictive. Pas de nouveau 60 % confirmé, pas de promotion, réserve fermée, TWIN non apparié. [Code](run.py) · [Métriques](metrics.json), sans observations individuelles ni paramètres. 
