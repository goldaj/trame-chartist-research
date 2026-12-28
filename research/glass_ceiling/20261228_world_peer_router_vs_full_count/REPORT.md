# Audit apparié du routeur des pairs contre COUNT complet

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/5b1c373f4687c88454b8f5831c5bcfdde22abaf7/research/glass_ceiling/20261228_world_peer_router_vs_full_count/PROTOCOL.md). Les 80 scores du lot routeur et 8 COUNT complets historiques sont reproduits à 1e-12, 16 SHA vérifiées. 40 rejeux descriptifs de décisions déjà définies, pas de nouveau backtest ni nouvelle combinaison. Une erreur d'indexation de sous-groupe NumPy a interrompu le premier calcul avant émission d'agrégats ; correction de l'indexation sans modifier règles, puis tous contrôles réussis.

| Actif / fenêtre | COUNT complet | COUNT court | STATIC | ROLL30 | AGREE30 | Oracle complet+AGREE (non causal) |
|---|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,968 % | 51,005 % | 49,674 % | 50,805 % | 51,370 % | 53,581 % |
| BTC 2020–21 | 59,011 % | 57,362 % | 58,223 % | 57,429 % | 58,434 % | 59,988 % |
| ETH 2019 | 53,396 % | 53,396 % | 55,844 % | 55,619 % | 54,962 % | 64,642 % |
| ETH 2020–21 | 55,506 % | 57,591 % | 56,597 % | 55,907 % | 56,735 % | 61,627 % |
| XRP 2019 | 56,689 % | 56,267 % | 56,787 % | 56,554 % | 57,474 % | 63,265 % |
| XRP 2020–21 | 57,538 % | 55,998 % | 57,087 % | 57,945 % | 56,761 % | 63,416 % |
| LTC 2019 | 53,724 % | 53,311 % | 55,233 % | 55,495 % | 53,604 % | 58,048 % |
| LTC 2020–21 | 51,533 % | 54,096 % | 52,557 % | 52,184 % | 54,324 % | 61,596 % |

**BTC : le gain local ne résiste pas au témoin fort apparié.** 58,434 % AGREE30 vs 59,011 % complet, 7 corrections et 11 dégradations (R[4,3]/H[7,4] par classe), −4 bonnes réponses nettes, borne −1,505 point. Par année et état des pairs (unanime = les trois signes identiques, pas nécessairement celui du BTC) :

| Année | Groupe | Réparations (baisse/hausse) | Dégradations (baisse/hausse) |
|---|---|---|---|
| 2020 | mixed | 3/0 | 0/2 |
| 2020 | unanimous | 0/0 | 2/0 |
| 2021 | mixed | 1/0 | 0/2 |
| 2021 | unanimous | 0/3 | 5/0 |

L'oracle qui connaîtrait chaque bonne réponse plafonne même à **59,988 %** pour les seules deux décisions BTC sur ce lot. Ce n'est pas une borne pour toutes grammaires, mais chercher un mélange optimal de ces deux vecteurs ne peut pas suffire à dépasser60 sur cette cohorte, à définition de cible et seuil inchangés. Ne pas retuner. En 2019 AGREE inférieur au complet, borne−2,210. LTC récent AGREE54,324 % vs51,533 complet, mais COUNT court54,096 % et pas de preuve contre le meilleur témoin local ; pas de transfert. 

Aucun 60 % confirmé indépendamment, réserve fermée, TWIN non apparié. [Code](run.py) · [Métriques](metrics.json), sans vecteurs, tables ni données individuelles.
