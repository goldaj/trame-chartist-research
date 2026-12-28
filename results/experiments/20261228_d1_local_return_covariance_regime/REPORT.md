# Régimes locaux de covariance des retours J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/2e891945bdd854df7dd8fd134d1b9c217ff405f1/results/experiments/20261228_d1_local_return_covariance_regime/PROTOCOL.md). 15 625 suites synthétiques de six entiers × deux retards =31 250 vérifications de covariance par différence de paires, invariances affines et renversement du temps. 54 évaluations, neuf bras ; pas de nouvelle source. Les retours log et signes sont connus à l'origine, fenêtre fixe32, origine commune t≥33. 

| Fenêtre | LAST | MAG | BOTH | DIRECT | DIRECT-SIGN |
|---|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 44,059 % | 47,401 % | 49,925 % | 53,731 % |
| 2016 | 46,932 % | 48,736 % | 50,705 % | 51,264 % | 49,762 % |
| 2017 | 46,597 % | 49,178 % | 48,319 % | 47,827 % | 46,690 % |
| 2018 | 44,368 % | 45,553 % | 48,033 % | 52,322 % | 50,656 % |
| 2019 | 51,005 % | 51,005 % | 55,010 % | 51,038 % | 52,086 % |
| 2020–21 | 57,362 % | 57,362 % | 53,868 % | 54,635 % | 56,789 % |

**2020–21 :** cov1 et cov2 non nulles ; 231 états (--),324(-+),132(+-),44(++). MAG et SIGN reproduisent exactement les 731 décisions de LAST alors que leurs tokens diffèrent sur123 jours, MAG vs PERM378, vs LAG41. DIRECT causal commute vers persistance sur176 origines et obtient 54,635 % vs57,362 %, 18 bonnes réponses nettes perdues. DIRECT-SIGN 56,789 %, trois perdues. BOTH53,868 %. En 2015 DIRECT-SIGN 53,731 vs44,059 % ; RAW2016 53,150 vs46,932 %, RAW2017 52,882 vs46,597 %, mais échec récent. Changement de support t≥33 inverse LAST en2016 et2018 par rapport à certains lots précédents, donc gains sur faible témoin non extrapolables. 

La covariance locale estime une association des retours antérieurs et ne prouve pas une association du prochain signe en temps réel ; l'orientation locale directe et la table apprise ne transportent pas. Ne pas retoucher les fenêtres. Aucun 60 % confirmé indépendamment, réserve fermée, TWIN non apparié. [Code](run.js) · [Métriques](metrics.json), sans observations ou prédictions individuelles.
