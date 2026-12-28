# Frontière causale de désaccord prix/volume signé J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/1bc738d17b9f774a0800da204e393f85438a5b41/results/experiments/20261228_d1_signed_volume_discordance_boundary/PROTOCOL.md). 32 768 suites synthétiques et 163 840 vérifications de préfixe, réflexion et invariance d'échelle réussies ; plafonds 8 et 4 vérifiés. 54 ajustements/rejeux historiques sur six fenêtres, sans réserve, avec neuf bras appariés.

| Fenêtre | LAST | JOINT | FIXED | UNIT | LAG | Fermetures DYN/FIXED/UNIT/LAG |
|---|---:|---:|---:|---:|---:|---|
| 2015 | 44,059 % | 47,082 % | 53,014 % | 51,273 % | 52,783 % | 66/91/54/82 |
| 2016 | 53,068 % | 51,529 % | 52,015 % | 51,273 % | 47,674 % | 59/92/55/71 |
| 2017 | 46,597 % | 44,876 % | 51,177 % | 51,636 % | 48,856 % | 61/91/56/61 |
| 2018 | 44,368 % | 53,645 % | 51,837 % | 52,464 % | 53,323 % | 63/91/53/76 |
| 2019 | 51,005 % | 51,470 % | 54,629 % | 51,537 % | 54,760 % | 68/91/54/77 |
| 2020–21 | 57,362 % | 52,422 % | 53,059 % | 53,342 % | 53,424 % | 130/183/113/160 |

2020–21 : 130 fermetures DYN, durée moyenne 5,592 bougies, contre 183/4 pour FIXED, 113/6,478 UNIT et 160/4,550 LAG. 633/731 alphabets JOINT diffèrent de FIXED. JOINT obtient 52,422 % contre 57,362 % LAST (127 réparations et 163 dégradations ; borne −8,584 points) ; FIXED 53,059 %. Le gain 2018 (JOINT 53,645 % contre LAST 44,368 %, borne +3,490 points) ne se transporte pas. LAST 2018 s'inverse par rapport au lot démarrant t=10 à cause du support TRAIN t=18 ; ce n'est pas une amélioration absolue. La durée et le contenu du token changent ensemble ; pas d'attribution causale à un seul facteur. Le « volume signé » est un proxy, pas un vrai flux d'ordres. Aucun 60 % confirmé, no-go promotion. 

[Code](run.js) · [Métriques agrégées](metrics.json), données pré-2022 épinglées ; rejeu `node run.js <CSV tronqué lignes 1–3654>`. Pas d'appariement TWIN. Aucun prix, vecteur individuel ni poids publié.
