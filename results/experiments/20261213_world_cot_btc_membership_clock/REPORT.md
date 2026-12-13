# WORLD — Calendrier COT et continuité de l'univers CME/Cboe

Ne pas fusionner les états pré- et post-Cboe avec une valeur zéro imputée. La CFTC confirme [l’entrée de Cboe 1330E1 le 22 décembre 2017](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm). Il est encore visible dans le [rapport observé au 7 mai 2019](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf050719.htm). Au [25 juin 2019](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf062519.htm), il n'apparaît plus, alors que le CME 133741 subsiste. L'[avis Cboe de juin](https://cdn.cboe.com/resources/product_update/2019/New-CFE-Products-to-be-Added-in-June-2019.pdf#page=2) indique qu'aucun nouveau contrat XBT n'est ajouté. Cela borne la rupture mais ne prouve pas la première édition exacte sans Cboe ; la tentative de vérifier le 18 juin n’a pas abouti. Conserver un champ d'appartenance, sans fabriquer un rendement de composition entre univers différents.

Trois ruptures du calendrier nominal ont une conséquence directe pour J+1 :

- **2018–19**, la première reprise annoncée passe du 28 décembre au 1er février, soit **35 jours** après la date prévue, 39 jours après les positions du 24 décembre. Le programme prévoit mardi et vendredi au rattrapage.
- **Décembre 2020**, les positions du lundi 21 sont publiées le lundi 28, soit **7 jours** après observation.
- **Juin 2021**, le bulletin des positions du 15 est déplacé du vendredi 18 au lundi 21, soit **3 jours** après la date prévue.

Sources : [avis de rattrapage 2019](https://www.cftc.gov/PressRoom/PressReleases/7864-19) et [annonces spéciales CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm). La publication annoncée n’est pas une trace de réception. Ne joindre aucun contenu avant la première date admissible ; ne pas étiqueter les publications absentes comme zéro, et conserver les positions CME seules après le changement de composition. Aucun backtest ni réserve.
