# À code TEST identique, 22 changements TRAIN suffisent à déplacer 259 décisions

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 65 536 fixtures, 116 préfixes, deux replays identiques (8,940 et 8,332 s). 42 scores dont 18 témoins rejoués.

| Fenêtre | Codes distincts TRAIN / TEST | Fit seul à lecture ANY | Fit seul à lecture UNIQUE | Contenu seul table ANY / UNIQUE / SHARED |
|---|---:|---:|---:|---:|
| 2015 | 9 / 1 | 0 | 0 | 0 / 0 / 0 |
| 2016 | 9 / 4 | 8 | 8 | 4 / 4 / 4 |
| 2017 | 10 / 6 | 140 | 140 | 6 / 6 / 1 |
| 2018 | 14 / 2 | 18 | 19 | 1 / 2 / 1 |
| 2019 | 20 / 3 | 0 | 0 | 2 / 2 / 2 |
| 2020–2021 | 22 / 7 | 259 | 253 | 7 / 1 / 1 |

**Contrôle principal :** en 2020–21 seulement 7 codes TEST distincts sur 731 ; garder la lecture ANY mais changer la table à partir des 22 codes TRAIN distincts déplace 259 décisions. La lecture UNIQUE à table différente en déplace 253. À table fixe, la différence de contenu déplace 7 (ANY), 1 (UNIQUE), 1 (SHARED). L'hypothèse structurelle est donc vérifiée sur ce lot, et également en 2017 (140 bascules à lecture identique pour 10 codes TRAIN distincts). En 2015 et 2019, changer les tables ne change aucune décision à lecture identique, donc la sensibilité n'est pas universelle.

| Fenêtre | LAST | ANY-ANY | UNIQUE-UNIQUE | ANY-UNIQUE | UNIQUE-ANY | SHARED-ANY | SHARED-UNIQUE |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 46,818 | 46,818 | 46,818 | 46,818 | 46,818 | 46,818 |
| 2016 | 46,932 | 50,247 | 50,559 | 50,888 | 49,918 | 50,247 | 50,888 |
| 2017 | 53,403 | 54,278 | 49,614 | 55,200 | 49,860 | 54,124 | 54,462 |
| 2018 | 55,632 | 51,287 | 48,441 | 51,008 | 48,452 | 51,287 | 51,008 |
| 2019 | 48,995 | 48,846 | 49,394 | 49,394 | 48,846 | 48,846 | 49,394 |
| 2020–2021 | 57,362 | 46,864 | 50,595 | 46,389 | 50,721 | 50,969 | 50,843 |

**Aucun progrès prédictif récent :** SHARED-ANY 50,969 % vs LAST 57,362 %, borne −9,350 pp ; même table SHARED-UNIQUE 50,843 %. Les modèles refaits ne doivent pas être comparés comme si la différence ne provenait que du token courant. La variation de masse dans les cellules TRAIN observées avec lissage fixe est suffisante pour modifier le décodeur ; aucune causalité économique attribuée. Une future analyse peut isoler les cellules TRAIN près du seuil avant TEST, sans utiliser cette observation pour retuner les fenêtres. Réserve fermée ; pas de diffusion individuelle.
