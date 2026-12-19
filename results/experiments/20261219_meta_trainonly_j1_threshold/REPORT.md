# BTC J+1 : le seuil calibré en 2019 ne se transporte pas

Sur 731 dates identiques, le seuil gelé en 2019 fait **50,960 %** pour la logistique contre **51,151 %** à 0,50, et **51,241 %** pour l'arbre contre **54,485 %** à 0,50. Référence TWIN **56,317 %**. Bornes unilatérales 95 % contre seuil fixe −3,288 et −5,782 pts. Sur la calibration, les deux choix amélioraient le score d'environ +3,28 et +1,01 pts. Aucun transport. Le seuil ne change pas l'AUC (scores classés identiques) ; l'AUC antérieure du parent ne doit pas être réutilisée car les fits ici s'arrêtent en 2018.

355 jours TRAIN en 2018, 365 jours de calibration 2019, 731 en DEV 2020/21 ; aucune adaptation en DEV. Deux exécutions CPU monothread à l'identique, agrégat SHA-256 `83e34945a8cc8a464bd19e45b011618c56d9411b54e2f0fb15da9f537af68e08`. Aucun prix de réserve. [Protocole](PROTOCOL.md) · [Code](run.py) · [Chiffres](metrics.json)
