# Mémoire locale et coupe conjointe : différences de structure sans transport J+1

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). Préfixe Bitstamp D1 2012–2021 ; 1 297 fixtures (dont 1 296 trajectoires de deux instants et le cas asynchrone explicite), 116 contrôles de préfixe, deux exécutions identiques. Deux axes d'une seule source : largeur relative et volume. Les états sont calculés dans la fenêtre de huit bougies, pas à travers l'intégralité de la série. Les douze bras × six fenêtres donnent 72 scores, plus six oracles purement descriptifs.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 |
| COUNT | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 |
| RANK | 48,328 | 51,758 | 48,487 | 56,675 | 52,748 | 53,624 |
| LAST-RANK | 50,754 | 51,218 | 50,023 | 57,698 | 49,758 | 53,299 |
| LOCAL-CENTER | 43,712 | 46,447 | 50,361 | 54,193 | 49,806 | 53,694 |
| JOINT-CENTER | 47,184 | 47,408 | 48,580 | 52,133 | 51,884 | 52,646 |
| LAST-LOCAL-CENTER | 45,788 | 50,696 | 48,149 | 48,781 | 50,024 | 52,616 |
| LAST-JOINT-CENTER | 47,700 | 52,143 | 46,614 | 50,725 | 49,145 | 53,997 |
| LAST-LOCAL-AGE | 46,819 | 49,780 | 46,351 | 48,642 | 46,769 | 48,610 |
| LAST-JOINT-AGE | 52,900 | 46,886 | 50,588 | 54,277 | 49,527 | 51,353 |
| LAST-LOCAL-ROT | 48,529 | 51,200 | 51,175 | 46,118 | 47,600 | 48,163 |
| LAST-LOCAL-LAG | 48,313 | 51,658 | 49,885 | 52,702 | 50,972 | 51,944 |

| Année | Origines | Centres différents | Âges différents | Frontières locales / conjointes | Réinitialisations d'axes locales / conjointes |
|---|---:|---:|---:|---:|---:|
| 2015 | 365 | 58 | 163 | 720 / 623 | 953 / 1246 |
| 2016 | 366 | 73 | 193 | 748 / 633 | 905 / 1266 |
| 2017 | 365 | 65 | 176 | 687 / 578 | 854 / 1156 |
| 2018 | 365 | 81 | 179 | 711 / 591 | 888 / 1182 |
| 2019 | 365 | 70 | 161 | 682 / 593 | 877 / 1186 |
| 2020–21 | 731 | 182 | 374 | 1463 / 1286 | 1835 / 2572 |

Les deux modes réagissent réellement différemment : 2020–21, 182 centres et 374 classes d'âge différents sur 731 origines. Les frontières sont comptées dans des fenêtres qui se recouvrent, non comme 1 463 dates de marché distinctes. Le mode conjoint coupe moins de fois mais remet à zéro davantage d'axes (2 572 contre 1 835). LAST-LOCAL-CENTER modifie 297 décisions, répare 130 et en dégrade 167 : **52,616 % contre 57,362 % LAST**, borne appariée −8,781 pp. Face à LAST-JOINT-CENTER, −1,382 pp (borne −3,389) ; contre rotation +4,453 pp (borne +0,767), insuffisant face aux témoins primaires. En 2019, +1,029 pp contre LAST (84R81D, borne −5,005) mais retard supérieur à 50,972 %, et pas de gain robuste contre COUNT ou JOINT. Le gain structurel n'est pas un gain prédictif ; ne pas retuner les catégories d'âge ou la longueur sur ces fenêtres. Le témoin circulaire conserve les intervalles intra-fenêtre mais modifie la phase et donc les transitions. Les axes ne sont pas des sources indépendantes.

Oracle union de 98,055 à 99,452 %, purement rétrospectif, pas un routeur. Réserve 2022–26 fermée. Rejeu `node run.js PREFIXE_D1.csv` (empreinte contrôlée par le code). Aucun prix, modèle ni décision par origine publié.