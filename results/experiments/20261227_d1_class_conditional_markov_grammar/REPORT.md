# Grammaire générative : factoriser une vraisemblance ne stabilise pas le signal

[Protocole avant fit](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Six fenêtres chronologiques et six bras (36 ajustements/replays). Cohorte commune, mêmes huit signes observés. TWIN 56,317 % historique n'est pas apparié. Données limitées à 31 décembre 2021.

| Fenêtre | TRAIN | Test | LAST | WORD | BAG | POSITION | MARKOV | MARKOV-REVERSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1087 | 365 | 44,059 | 46,101 | 55,986 | 49,991 | 50,272 | 50,272 |
| 2016 | 1452 | 366 | 53,068 | 55,110 | 55,110 | 53,388 | 51,804 | 54,945 |
| 2017 | 1818 | 365 | 46,597 | 51,238 | 47,288 | 49,564 | 55,063 | 49,917 |
| 2018 | 2183 | 365 | 55,632 | 51,689 | 47,965 | 46,909 | 47,063 | 47,147 |
| 2019 | 2548 | 365 | 51,005 | 56,623 | 53,794 | 55,276 | 52,334 | 54,478 |
| 2020–21 | 2913 | 731 | 57,362 | 49,355 | 50,398 | 52,003 | 48,286 | 53,400 |

BA en %. BAG est une vraisemblance du comptage (somme sur 9 comptes), pas une distribution du mot sur 256 mots ; les autres modèles génératifs sont normalisés sur les mots. Les fixtures ont contrôlé les quatre distributions de mots, celle du compte, et l'échange des classes. Deux exécutions identiques. Les règles prédisent avec un rapport de vraisemblance d'un état connu, jamais avec la classe future observée. La classe future intervient uniquement dans TRAIN et le calcul des scores.

- En 2015, BAG donne 55,986 % vs LAST 44,059 % (+11,927 points, borne +7,380 pp). MARKOV 50,272 % (borne +1,726 pp), même décision que sa forme inversée. En 2017, MARKOV 55,063 % vs LAST 46,597 % (+8,466 points, borne +1,780) mais BAG 47,288 %. Ces fenêtres sont exploratoires, non indépendantes ; surtout le témoin LAST est faible.
- 2018 : tous les bras perdent face à LAST. En 2019, WORD 56,623 % contre 51,005 % mais borne −0,693 pp. Sur les 731 dates 2020/21, aucun bras ne transporte : dernier signe 57,362 %, meilleur autre MARKOV-REVERSE 53,400 %, MARKOV 48,286 % (209 réparations et 275 dommages, 484 changements). Les deux variantes Markov diffèrent réellement sur 213 jours. L'ordre du mot et la factorisation ne suffisent donc pas.
- La famille ne manque pas de capacité de décision : elle change de nombreuses décisions, mais la qualité relative dérive. Ne pas choisir rétrospectivement la meilleure grammaire annuelle. Le résultat suggère un test distinct où un état observable antérieur prédit la stabilité de la relation mot-classe, pas de nouveau seuil sur ces mêmes dates.

**Aucune promotion, aucun score à 60 % confirmé, réserve intacte.** Tests de source et résultats agrégés reproductibles, pas d'inférence de rentabilité.
