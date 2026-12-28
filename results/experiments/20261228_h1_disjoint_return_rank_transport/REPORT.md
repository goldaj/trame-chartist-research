# Transport du rang des rendements disjoints · H+1

[Protocole avant fit](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Gel](https://github.com/goldaj/trame-chartist-research/commit/378f7614bc3d6065f2e65e3e34245d6dd1457d48)

16 SHA Bitstamp exacts, 1 250 fixtures Python : 1 000 rangs dernier/premier distincts et 610 cas d'égalité, parité avec les trois nombres JS J1. Prix exacts en 10⁻⁸ USD, 8 heures de contexte et label à la prochaine, contiguïté testée. 8 751 TRAIN 2018, deux fenêtres DEV de 1 455 origines chacune ; aucune clé DEV inédite. 18 évaluations sans retune de J1.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 54,903 % | 57,119 % |
| COUNT | 50,634 % | 53,852 % |
| COUNT-LAST | 55,480 % | 57,534 % |
| SIGNED-RANK | 54,570 % | 57,260 % |
| ABS-RANK | 54,903 % | 57,119 % |
| FIRST-RANK | 54,903 % | 57,119 % |
| NEAR | 54,903 % | 57,119 % |
| FAR | 54,903 % | 57,119 % |
| JOINT | 54,579 % | 57,127 % |

COUNT-LAST améliore descriptivement LAST de 0,577 et 0,415 pp, respectivement bornes +0,026 et −0,145 pp ; 34 et 38 changements. Le rang signé et le rang conjoint ne battent pas COUNT-LAST ; le conjoint change 221 puis 226 décisions, bornes −2,605 et −1,998 pp face à COUNT-LAST. ABS-RANK, FIRST-RANK, NEAR et FAR reproduisent exactement les décisions LAST dans les deux fenêtres. Aucun bras ordinal ne satisfait le critère préenregistré. Le comptage plus simple mérite d'être distingué du rang et non présenté comme preuve du rang. Cohortes antérieures à la réserve, pas de CUT apparié, pas de validation confirmatoire ni promotion.
