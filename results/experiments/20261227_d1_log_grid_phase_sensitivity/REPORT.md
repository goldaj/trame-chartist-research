# Sensibilité à la quantification logarithmique — J+1

Préenregistrement [`380c3d6f092f395dc5da96a63e3aa81732f940fe`](https://github.com/goldaj/trame-chartist-research/commit/380c3d6f092f395dc5da96a63e3aa81732f940fe). 48 ajustements, six fenêtres, huit bras, fixture PASS, deux exécutions identiques. Source Bitstamp D1 2012–21, support identique, cible close-to-close originale jamais changée. Réserve fermée.

| Test | TRAIN | N | LAST | EXACT-TERNARY | 1bp P0 | 1bp P0,5 | 10bp P0 | 10bp P0,5 | 100bp P0 | 100bp P0,5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 721 | 365 | 44.059 | 43.760 | 43.760 | 43.760 | 43.743 | 43.993 | 45.486 | 45.719 |
| 2016 | 1086 | 366 | 53.068 | 53.068 | 53.068 | 53.068 | 53.700 | 53.617 | 53.617 | 45.183 |
| 2017 | 1452 | 365 | 46.597 | 46.597 | 46.597 | 46.827 | 46.489 | 46.597 | 49.468 | 46.567 |
| 2018 | 1817 | 365 | 44.368 | 44.368 | 44.368 | 44.368 | 55.094 | 49.473 | 54.894 | 45.322 |
| 2019 | 2182 | 365 | 51.005 | 51.005 | 51.005 | 51.005 | 51.288 | 51.521 | 50.787 | 51.256 |
| 2020–21 | 2547 | 731 | 57.362 | 57.362 | 57.739 | 57.362 | 57.285 | 58.116 | 56.222 | 56.399 |

BA en %. 2020/21 détail (la discordance de label futur est un diagnostic uniquement, jamais la cible des fits) :

| Bras | Zéros du token courant | Sens courant discordant | Label futur discordant | Bascules vs LAST | Réparations | Dommages | Borne gain pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | — | — | — | 0 | 0 | 0 | 0.000 |
| EXACT-TERNARY | 0 | 0 | 0 | 0 | 0 | 0 | 0.000 |
| LOG-1-P0 | 4 | 3 | 3 | 3 | 3 | 0 | 0.124 |
| LOG-1-P05 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000 |
| LOG-10-P0 | 10 | 5 | 5 | 5 | 2 | 3 | -0.569 |
| LOG-10-P05 | 13 | 6 | 6 | 6 | 6 | 0 | 0.369 |
| LOG-100-P0 | 106 | 64 | 64 | 42 | 15 | 27 | -2.579 |
| LOG-100-P05 | 110 | 56 | 56 | 56 | 27 | 29 | -2.431 |

**Observation importante :** en 2018 grille 10bp phase 0 donne 55,094 % contre LAST 44,368 %, 363 bascules alors que seules deux directions de token courant diffèrent. Phase 0,5 donne 49,473 %, 178 bascules. La petite perturbation du dictionnaire TRAIN et des vraisemblances peut inverser massivement une orientation fragile ; ce n'est pas un gain d'information à chacune de ces origines. En 2016, les deux phases 100bp donnent 53,617 % et 45,183 %, même finesse mais repère arbitraire différent.

En 2020/21, phase 0 à 1bp et phase 0,5 à 10bp donnent des gains descriptifs positifs avec borne positive (3 et 6 réparations, zéro dommage), mais les phases alternatives ne les reproduisent pas (respectivement zéro bascule et 2 réparations/3 dommages). Les six cas de 10bp ne peuvent être attribués à une propriété générique de la résolution, et ne justifient pas de choisir cette phase après observation. La grille grossière modifie aussi les véritables étiquettes si on redéfinit la cible : 64/731 et 56/731. **Les labels du présent test sont restés les labels exacts**. La sensibilité à une origine de grille arbitraire devrait être un contrôle standard de robustesse pour tout découpage par seuil.

Aucun candidat promu, CUT/TWIN descriptifs non appariés. Reproductibilité `node runner.js <CSV borné exact>`. 
