# Apprendre davantage des grands mouvements ? J+1

Protocole avant fit 162cda1c98ad9d2e25cea30fc65b3c9e0e2663d9. 90 ajustements (5 poids ×3 alphabets ×6 fenêtres), deux replays identiques et masse de chaque classe conservée. L'amplitude du label TRAIN est connue après sa clôture ; aucun poids d'évaluation ni information future du test, mêmes labels et dates.

| Fenêtre | LAST uniforme | LAST grands | LAST petits | LAST retard | LAST rotation | WORD uniforme | WORD grands |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44,059 % | 44,059 % | 44,059 % | 44,059 % | 44,059 % | 46,101 % | 46,301 % |
| 2016–2016 | 53,068 % | 46,932 % | 53,068 % | 53,068 % | 53,068 % | 55,110 % | 49,991 % |
| 2017–2017 | 46,597 % | 53,403 % | 46,597 % | 46,597 % | 46,597 % | 51,238 % | 47,213 % |
| 2018–2018 | 55,632 % | 44,368 % | 55,632 % | 55,632 % | 55,632 % | 51,689 % | 50,915 % |
| 2019–2019 | 51,005 % | 48,995 % | 51,005 % | 51,005 % | 51,005 % | 56,640 % | 52,318 % |
| 2020–2021 | 57,362 % | 42,638 % | 57,362 % | 57,362 % | 57,362 % | 49,830 % | 49,861 % |

**L'effet de la pondération n'est pas seulement une question de quantité.** LARGE-LAST inverse intégralement le vecteur de décision face à UNIFORM dans 5/6 fenêtres (2016, 2017, 2018, 2019, 2020–21), mais seulement 2017 améliore le témoin (borne +0,192 pp). 2020–21 : 42,638 % contre 57,362 %, borne −21,012 pp ; SMALL, LAG et ROTATE31 ont tous les mêmes décisions que LAST uniforme. La pondération LARGE peut donc changer l'orientation de l'association tout en conservant la masse de chaque classe. Ce constat est descriptif, ne prouve pas une causalité et ne justifie pas une inférence directionnelle basée sur l'amplitude future. WORD-LARGE ne gagne pas robustement sur WORD uniforme. Aucun transport. Le bruit des petits mouvements n'est pas démontré ; l'hypothèse que les grands mouvements enseignent mieux la direction est infirmée sur ces lots.

Pas de promotion ni réserve ouverte. TWIN gelé non apparié. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
