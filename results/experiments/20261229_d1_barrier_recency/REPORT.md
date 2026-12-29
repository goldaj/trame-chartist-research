# Âge du dernier contact de barrière : une modification rare du token peut modifier beaucoup de décisions

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 65 536 fixtures exhaustives, 116 préfixes, deux replays identiques (14,722 et 14,545 s). 54 scores + six oracles distincts.

| Fenêtre | LAST | COUNT | SIDE | AGE | SIDE+AGE | ROT | LAG | UNIQUE AGE | DOUBLE AGE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 50,072 | 46,818 | 52,482 | 48,944 | 48,179 | 46,818 | 45,389 |
| 2016 | 46,932 | 54,954 | 49,020 | 50,247 | 51,804 | 49,615 | 49,496 | 50,559 | 48,068 |
| 2017 | 53,403 | 49,180 | 47,674 | 54,278 | 51,837 | 51,470 | 52,913 | 49,614 | 49,724 |
| 2018 | 55,632 | 51,347 | 55,141 | 51,287 | 47,964 | 58,973 | 47,985 | 48,441 | 56,707 |
| 2019 | 48,995 | 50,239 | 49,958 | 48,846 | 48,263 | 50,541 | 55,608 | 49,394 | 48,373 |
| 2020–2021 | 57,362 | 52,992 | 51,704 | 46,864 | 49,254 | 49,192 | 51,533 | 50,595 | 56,461 |

**Dernière fenêtre** : 544/731 contacts au jour courant, 87 âge 1–2, 54 âge 3–4, 14 âge 5–7, 32 aucun. Rotation change l'âge pour 427/731, retard pour 292. Le côté et l'âge combinés donnent 49,254 % vs LAST 57,362 %, 150R204D (borne −12,309 pp), également sous SIDE et LAG. La rotation est presque à égalité (49,192 %), mais 222 décisions diffèrent ; pas d'égalité de prévision. L'âge de la double touche donne 56,461 %, 13R19D (borne −1,757 pp).

**Effet du fit à isoler :** l'âge de la dernière touche unique diffère de l'âge de toute touche uniquement 7 fois sur 731 TEST. Pourtant LAST-AGE et LAST-UNIQUE-AGE changent 564 et 322 décisions vs LAST, respectivement ; leur distance de Hamming est donc au moins 242, dont au moins 235 sur des codes TEST identiques. Les historiques d'ajustement sont différents et le modèle est refait, donc on ne peut attribuer ces bascules à la présence du nouveau symbole au moment courant. Contrôle futur : même table avec masquage de l'âge ou même décodeur entraîné sur versions parallèles.

2015 SIDE+AGE bat LAST (52,482 vs44,059), SIDE et ROT avec bornes positives, pas LAG et reste sous COUNT55,274. 2018 rotation 58,973 % vs LAST55,632 %, borne −2,259 pp : ne pas promouvoir le témoin. Oracles d'union 88,133 à 97,316 %, incompatibles avec une preuve de prévision ; multiplicité et choix a posteriori. Aucun transport. Réserve fermée ; aucun prix ou choix par origine.
