# BTC H+1 ancien : normaliser le volume par heure change peu de décisions

Sur 2 184 heures appariées, **51,080 %** de balanced accuracy pour le volume résiduel, contre **50,900 %** témoin OHLCV et **50,925 %** horloge déplacée de douze heures. L’horloge correcte modifie 32 décisions (18 réparations, 14 dommages), l’horloge déplacée 315 (158 réparations, 157 dommages), face au même témoin. Le nombre de décisions modifiées n’est pas à lui seul un effet prédictif ; les bornes unilatérales du vrai résidu sont négatives face aux deux témoins (−0,199 et −1,253 pt). Aucun transport.

1 988 heures TRAIN ; médianes de volume calculées uniquement sur TRAIN, aucune cible ne dépend d'une bougie ouverte. Deux runs CPU monothread à l'identique, agrégat SHA-256 `acd93130409c0f8bc8fd44fd89aa0ffeabc053d398a30da63c0c3b6eda1766d9`. Réserve intacte. [Protocole](PROTOCOL.md) · [Code](run.py) · [Chiffres](metrics.json)
