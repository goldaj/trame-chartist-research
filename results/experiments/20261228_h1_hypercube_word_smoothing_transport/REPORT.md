# Transfert horaire de la diffusion sur hypercube

[Protocole préalable](PROTOCOL.md), `00d275f38b434c4bfef16a9a81ead7f09fa7b078`. 8 fits/16 évaluations, 8 751 TRAIN 2018, deux fenêtres de 1 455 TEST. 327 680 comparaisons de coefficients synthétiques, identités de mélange vérifiées.

| TEST | LAST | BAG | WORD | DIFFUSE | LOCK-LAST | LOCK-FIRST | HALF-LAST | HALF-ALL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,903 % | 51,316 % | 54,117 % | 54,876 % | 54,432 % | 54,392 % | 54,903 % | 50,000 % |
| 2019NovDec | 57,119 % | 54,415 % | 53,724 % | 54,571 % | 55,064 % | 54,029 % | 57,119 % | 50,000 % |

**La calibration de WORD s'améliore aux deux horizons, pas le score directionnel.** H+1 DIFFUSE NLL 0,687944 contre WORD 0,700179 en août/sept et 0,686570 contre 0,699356 en nov/déc. Le premier NLL est même légèrement inférieur à LAST 0,688674, sans gain de direction : BA 54,876 % vs LAST 54,903 % (166 changements, borne −1,596 pp) puis 54,571 vs 57,119 (149 changements, borne −4,126 pp). LOCK-LAST 55,064 % sur seconde fenêtre ne bat pas LAST, borne −3,345 pp. Aucun noyau ne montre une borne positive vs WORD sur les deux fenêtres. HALF-LAST exactement LAST (probabilité à 1e-12 et décisions) et HALF-ALL 50 % ; invariants transférés.

Distinguer qualité de distribution et gain de classement/décision. Les noyaux ont changé les choix mais n'ont pas apporté le signal de correction recherché ; ne pas retuner les probabilités de flip sur TEST. [Code](run.py), [agrégats](metrics.json), deux sorties identiques SHA-256 `fe623ce4ec915071103398e6468a1066d36c48153eb438ed1dcde7f30413ab96`, quatre répertoires natifs 2018 S1/T3/T4 et 2019, SHA vérifiés. CUT gelé non apparié, aucune réserve ni ordre, pas de prix, de poids ou de cas individuel publié. Aucun résultat de confirmation indépendante.
