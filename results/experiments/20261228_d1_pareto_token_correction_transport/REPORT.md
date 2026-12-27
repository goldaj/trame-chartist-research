# Correction Pareto transférée à J+1

[Protocole préalable](PROTOCOL.md), `444641926493c4abbb176d82d4613468c0faee3a`. 1 087 TRAIN initial, 731 CAL 2015–16, TEST en quatre fenêtres ; 72 évaluations. Contrairement à H+1, les masques activent : WORD 365 désaccords CAL et 3/2/1 états admissibles BA/RAW/PARETO ; DIFFUSE 337 et 2/2/1. Les masques PARETO impliquent BA et RAW positives en CAL. 

| Menu / TEST | LAST | WORD | DIFFUSE | WORD-BA | WORD-RAW | WORD-PARETO | DIFFUSE-BA | DIFFUSE-RAW | DIFFUSE-PARETO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FIXED 2017–2017 | 53,403 % | 50,806 % | 51,099 % | 51,990 % | 52,573 % | 53,880 % | 54,432 % | 54,432 % | 54,110 % |
| FIXED 2018–2018 | 44,368 % | 45,813 % | 46,340 % | 49,176 % | 48,907 % | 47,710 % | 49,218 % | 49,218 % | 49,075 % |
| FIXED 2019–2019 | 48,995 % | 55,624 % | 56,389 % | 52,700 % | 52,152 % | 50,541 % | 53,498 % | 53,498 % | 50,292 % |
| FIXED 2020–2021 | 42,638 % | 51,715 % | 52,422 % | 49,851 % | 49,174 % | 43,567 % | 50,106 % | 50,106 % | 43,692 % |
| REFIT 2017–2017 | 46,597 % | 51,238 % | 51,177 % | 48,519 % | 47,090 % | 46,415 % | 48,965 % | 48,965 % | 46,752 % |
| REFIT 2018–2018 | 55,632 % | 51,721 % | 50,862 % | 50,667 % | 51,515 % | 52,127 % | 49,881 % | 49,881 % | 52,654 % |
| REFIT 2019–2019 | 51,005 % | 56,407 % | 55,642 % | 57,704 % | 56,224 % | 52,834 % | 56,007 % | 56,007 % | 53,964 % |
| REFIT 2020–2021 | 57,362 % | 50,982 % | 52,088 % | 53,118 % | 53,338 % | 55,744 % | 54,445 % | 54,445 % | 55,744 % |

**Pas de transport.** REFIT WORD-BA 2019 atteint 57,704 % vs LAST51,005, borne +1,883 pp ; exactitude brute +6,849 pp, borne +2,192 pp, net +3 classe0 et +22 classe1 (25 bonnes réponses de plus sur 365). Mais 2020/21 la même règle tombe à 53,118 % contre 57,362, borne −7,372 pp et exactitude brute −3,420 pp. PARETO ne garantit pas de gains par classe sur TEST : les deux variantes REFIT récentes font 55,744 %, 78 choix changés chacune, 6/29 réparations et 31/12 dégradations (−8 bonnes réponses). Aucun candidat ne satisfait le critère annoncé de transport. Les grands gains de FIXED récente s'appuient sur un repère de 42,638 % dont la direction s'inverse face à REFIT 57,362 %, connus sur ces mêmes dates ; ne pas assimiler correction d'un témoin fragile à une percée.

Cette étude illustre la différence entre support d'activation, gain par classe dans CAL, et transport des corrections. Même la règle prudente peut sacrifier une classe à un autre régime ; ne pas retuner l'état, le seuil ou les masques sur TEST. [Code](run.js) et [agrégats](metrics.json), deux sorties identiques sur historique Bitstamp tronqué (FNV-1a et dates vérifiés). TWIN gelé non apparié, réserve fermée, aucun prix, poids, prévision individuelle ni ordre publié. Pas de promotion.
