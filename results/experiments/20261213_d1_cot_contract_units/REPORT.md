# J+1 — Les positions CME et Cboe ne se lisent pas dans la même unité

Sur trois éditions historiques TFF *Futures Only* de la CFTC, compare les positions nettes des fonds à levier rapportées à l'intérêt ouvert, séparément par place. Le contrat **Cboe 1330E1 vaut 1 BTC**, celui de **CME 133741 vaut 5 BTC**. L'agrégat pondéré par le nominal BTC sert ici uniquement de diagnostic de format.

| Date d'observation | Cboe | CME | Agrégat en notionnel BTC | Addition brute des contrats (témoin erroné) |
|---|---:|---:|---:|---:|
| 31 juillet 2018 | −22,20 % | −8,06 % | −11,37 % | −16,60 % |
| 7 août 2018 | −23,37 % | +0,99 % | −5,00 % | −14,11 % |
| 28 août 2018 | −23,26 % | −2,01 % | −6,76 % | −14,55 % |

CME franchit zéro à deux reprises, tandis que Cboe reste négatif ; un seul token agrégé perd ces désaccords. L'amélioration du 31 juillet au 7 août paraît +2,49 points si l'on additionne les contrats, contre +6,37 avec les unités correctes. Des positions de catégories différentes ne mesurent ni le flux d'exécution ni des participants distincts entre places. Le contrat CME a été introduit en décembre 2017 ; on ne peut pas produire ce signal sur le TRAIN pré-2017. Les trois dates du tableau sont celles des positions, pas celles où un modèle en disposait. Retrouver les avis de diffusion d'origine et gérer séparément l'arrêt Cboe ; ne pas assimiler un contrat retiré à une position nulle. Pas de jointure BTC, score ni nouvel ajustement.

Sources primaires : [CFTC, 31 juillet](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf073118.htm), [7 août](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf080718.htm), [28 août](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf082818.htm) ; [déclaration de lancement CME](https://www.cftc.gov/filings/ptc/ptc120117cmedcm001.pdf). Calcul : différence longs–shorts, puis division par l’intérêt ouvert sur chaque place ; sommation des numérateurs et des dénominateurs après la conversion de chaque terme CME par cinq.
