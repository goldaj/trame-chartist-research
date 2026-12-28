# Grille décimale ronde J+1 : pas de transport
Préenregistrement 60142183590b024fc64e38c51b328397b0c3012b. 30 800 fixtures de changement d'échelle, 4 états légaux, CSV FNV vérifié, 6 fenêtres temporelles, 48 évaluations.
| DEV | LAST | CROSS | CROSSSHIFT | TOUCH | JOINT | JOINTSHIFT | LAGJOINT | HALF | JOINT : bornes vs LAST / JOINTSHIFT (pp) | Rebases |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 2015–2015 | 44,059 | 44,059 | 44,059 | 44,059 | 48,627 | 44,059 | 45,340 | 44,059 | 2,086 / 2,086 | 0 |
| 2016–2016 | 46,932 | 46,401 | 51,822 | 48,480 | 44,881 | 51,822 | 52,701 | 46,740 | -5,549 / -11,862 | 0 |
| 2017–2017 | 46,597 | 46,732 | 49,053 | 46,874 | 47,179 | 49,053 | 49,085 | 51,728 | -2,842 / -6,406 | 10 |
| 2018–2018 | 44,368 | 57,276 | 51,105 | 54,836 | 55,690 | 50,595 | 54,336 | 51,879 | 6,164 / 1,248 | 9 |
| 2019–2019 | 51,005 | 52,917 | 52,056 | 51,620 | 52,917 | 52,056 | 48,810 | 46,667 | -3,454 / -4,258 | 10 |
| 2020–2021 | 57,362 | 51,402 | 55,569 | 54,959 | 51,402 | 53,390 | 52,205 | 54,160 | -10,384 / -5,391 | 11 |

**Conclusion.** Le CROSS de 2018 donne 57,276 % vs LAST 44,368 %, 156 réparations/109 dommages, borne +8,213 pp (vs JOINTSHIFT +2,714 pp), JOINT 55,690 % vs LAST +6,164 et JOINTSHIFT +1,248. Le témoin LAST 2018 est inversé par rapport à des lots au support TRAIN plus long ; ne pas assimiler cette amélioration à un dépassement de TWIN. En 2020/21 CROSS et JOINT 51,402 % contre LAST 57,362 %, 104R/145H, borne −10,384 pp ; JOINTSHIFT 53,390 %, borne de JOINT vs JOINTSHIFT −5,391. 227/731 états joints différents du décalage et 11 changements de grille. Le gain ancien ne se transporte donc pas. TWIN gelé descriptif 56,317 %, non apparié. Pas de nouvelle taille de grille ou retune : niveau de prix et régime peuvent expliquer des différences sans connaissance du mécanisme de marché.

Toutes les bornes, NLL et bascules dans [agrégats](metrics.json), [code](run.js) et [protocole](PROTOCOL.md). Reproduction `node run.js <CSV préqualifié tronqué strictement lignes 1–3654>`; vérification FNV avant calcul. Aucun prix ou vecteur de prédictions publié. Réserve fermée ; aucun 60 % confirmé.
