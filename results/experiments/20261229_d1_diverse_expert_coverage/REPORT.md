# J+1 — Huit experts hétérogènes, oracle et routeurs disjoints

[Protocole préenregistré](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

Deux reproductions identiques. 3632 origines avant découpage, 6 fenêtres, 12 bras = 72 évaluations. FNV 8bc16902c74ab2e0, aucune réserve. Comparaison sur mêmes origines et cibles.

| Fenêtre | N | TRAIN base / routeur | LAST BA % | COUNT8 | Meilleur expert hors LAST/COUNT8 (descriptif) | Vote | Signature | Oracle 8 (a posteriori) | Signatures inédites (origines) |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|
| 2015 | 365 | 710/365 | 44,059 | 55,274 | RANGEVOL 49,573 | 45,585 | 48,679 | 97,324 | 42 |
| 2016 | 366 | 1075/365 | 46,932 | 54,954 | RANGEVOL 49,267 | 46,200 | 55,293 | 97,134 | 55 |
| 2017 | 365 | 1440/366 | 46,597 | 49,180 | TREND20 55,292 | 50,929 | 50,054 | 100,000 | 63 |
| 2018 | 365 | 1806/365 | 55,632 | 51,347 | CLOSELOCATION 54,246 | 55,126 | 50,835 | 96,121 | 63 |
| 2019 | 365 | 2171/365 | 48,995 | 50,239 | VOLUMESHIFT 54,261 | 50,455 | 49,555 | 100,000 | 58 |
| 2020–21 | 731 | 2536/365 | 57,362 | 52,992 | CLOSELOCATION 57,132 | 56,507 | 52,527 | 97,236 | 87 |

**Lecture oracle.** Le pool donne des décisions très différentes, et sa couverture a posteriori est 96,121–100 %. Ce n'est pas une prévision : dès qu'un groupe propose les deux directions, un oracle qui connaît le prochain signe a raison par définition. Sur 2020/21, la meilleure paire a posteriori LAST/RANGEVOL couvre 82,176 % (418 désaccords/731), même si RANGEVOL seul ne fait que 50,137 %. CLOSELOCATION/RANGEVOL couvre 82,124 % et ne partage que 8 réparations face à LAST sur 187 en union ; la diversité est réelle au sens des vecteurs de décisions, pas une preuve d'indépendance économique ni de sélection causale. En 2017, LAST/TREND20 couvre 90,984 %, alors que TREND20 vaut 55,292 %. Une inversion systématique peut aussi créer une couverture parfaite : ne pas confondre cette métrique avec l'information.

**Routeurs.** Sur 2020/21, CLOSELOCATION 57,132 % contre LAST 57,362 %, borne −1,507 pp, vote 56,507 % borne −2,352 pp contre LAST ; SIGNATURE 52,527 %, 134 réparations et 134 dommages par rapport à COUNT8 (borne −3,584 pp). 85 signatures TRAIN, 122 test ; 87 origines inédites, le seuil de huit observations réduit encore le support. Les routes ne surpassent pas robustement le témoin le plus fort. En 2019, VOLUMESHIFT 54,261 % vs COUNT8 50,239 % mais borne −0,475 pp. Aucune promotion.

**Décision.** Le potentiel rétrospectif est beaucoup plus élevé que pour les pools d'alias (META085), mais la difficulté est d'estimer causalement la correction, pas de trouver à chaque instant une méthode qui aurait eu raison. Étudier une calibration par groupes de désaccords *hors échantillon*, supports suffisants et témoins inversés ; ne pas choisir la meilleure paire sur le monitor. Comparaison CUT/TWIN non revendiquée sans support par origine. Objectif 60 % non confirmé ; aucune sélection sur 2022–26.
