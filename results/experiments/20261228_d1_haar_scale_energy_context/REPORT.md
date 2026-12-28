# Énergie multirésolution de Haar J+1

**Verdict : aucune amélioration transportée.** Protocole ebd7a82836466d320e04bc0c481c2f523ceeb957. FNV source/grille confirmés, 6 561 mots synthétiques, identité d'énergie exacte et invariance miroir/réflexion/échelle vérifiées pour chacun. 3 172 rotations changent HIGH malgré inventaire et somme inchangés. Échelle dominante unique 4 544/1 288/478, 251 égalités. 54 évaluations, deux replays identiques du même JavaScript ; réserve fermée.

| Fenêtre | LAST | COUNT | NET | HIGH | WIN | COARSE | JOINT | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 (365) | 44.059 % | 56.571 % | 48.128 % | 45.685 % | 44.938 % | 48.280 % | 45.821 % | 45.632 % | 44.059 % |
| 2016–2016 (366) | 46.932 % | 55.256 % | 49.634 % | 53.645 % | 51.932 % | 50.321 % | 55.311 % | 45.623 % | 52.500 % |
| 2017–2017 (365) | 46.597 % | 49.180 % | 47.587 % | 51.790 % | 50.210 % | 50.898 % | 52.586 % | 47.076 % | 53.324 % |
| 2018–2018 (365) | 44.368 % | 50.620 % | 49.766 % | 49.670 % | 47.824 % | 50.988 % | 51.036 % | 48.381 % | 46.493 % |
| 2019–2019 (365) | 51.005 % | 50.506 % | 50.562 % | 48.568 % | 47.953 % | 50.739 % | 50.406 % | 51.005 % | 50.667 % |
| 2020–2021 (731) | 57.362 % | 53.320 % | 53.151 % | 52.397 % | 50.751 % | 50.651 % | 50.379 % | 55.502 % | 52.586 % |

### Lecture
- 2015 COUNT 56,571 % vs LAST 44,059 %, borne +6,250 pp ; aucun bras d'énergie n'atteint COUNT. 2016 JOINT 55,311 % vs LAST 46,932 %, borne +4,109 pp, mais COUNT55,256 %, borne du contraste −4,996 pp ; le lag reste un rival. 2017 JOINT52,586 % vs LAST46,597 %, +2,773 pp borne, mais LAG53,324 % et borne JOINT vs LAG −5,401 pp. Ce sont des gains locaux contre un témoin faible/inversé, pas contre les témoins pertinents.
- 2020/21 HIGH52,397 % vs LAST57,362 %, 129R/141H borne−8,478 pp ; JOINT50,379 % (120R175H borne−11,621), ROT55,502 %, LAG52,586 %. 505 HIGH, échelles dominantes 555/139/37 et aucune égalité sur 731 ; 373/350 discordances HIGH avec rotation/retard. L'énergie est donc distincte mais sans avantage directionnel.
- Le miroir temporel conserve les énergies, pas la direction du contraste de moitiés. Ne pas traiter des relectures synthétiques comme indépendantes. Les retours quantifiés en points de base n'altèrent pas la cible binaire. CUT/TWIN gelés non appariables ; aucune promotion ou réserve.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Prix et prédictions par origine non publiés.
