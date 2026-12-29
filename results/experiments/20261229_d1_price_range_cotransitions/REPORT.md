# Co-transitions du signe prix et de l'expansion de plage J+1

[Préenregistrement 6fdf02bc](https://github.com/goldaj/trame-chartist-research/commit/6fdf02bcdf50d20eedefa2b79fe9a20f8cb8de76) · [Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Réserve fermée.

La grammaire des transitions du signe de prix et de l'expansion de plage ne produit pas de gain directionnel robuste. À différence de l'ancienne comparaison de bits prix/volume, on observe les changements successifs de bit, leur concomitance et le signe du produit. Le jeton encode les deux types de simultanéité : (c+d)/2 changements de même signe et (c−d)/2 opposés. Les deux sont entiers non négatifs, l'inversion d'un mot inverse leur rôle, l'inversion des deux axes du temps laisse les quantités invariantes. Ces identités sont contrôlées exhaustivement, indépendamment de la classe future.

| TEST | n | LAST | COUNT8 | PRICE-CHANGES | RANGE-CHANGES | MARGINS | COCHANGE | SIGNED | JOINT | ROT-JOINT | REV-JOINT | OLDER-JOINT | PAIR-COUNT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 51,340 | 54,478 | 50,042 | 49,497 | 50,938 | 48,529 | 47,914 | 46,087 | 48,180 | 49,095 |
| 2016 | 366 | 46,932 | 54,954 | 49,194 | 48,297 | 45,678 | 46,694 | 50,989 | 47,042 | 49,954 | 45,476 | 48,617 | 47,005 |
| 2017 | 365 | 53,403 | 49,180 | 53,313 | 53,048 | 52,296 | 49,520 | 47,335 | 48,765 | 51,484 | 48,902 | 52,865 | 45,985 |
| 2018 | 365 | 55,632 | 51,347 | 55,659 | 46,861 | 54,220 | 49,860 | 51,668 | 50,951 | 45,290 | 48,479 | 50,635 | 48,838 |
| 2019 | 365 | 48,995 | 50,239 | 52,799 | 50,987 | 53,931 | 47,031 | 48,479 | 49,409 | 54,362 | 53,333 | 53,500 | 49,425 |
| 2020–21 | 731 | 57,362 | 52,992 | 48,853 | 46,711 | 46,588 | 47,612 | 48,022 | 47,403 | 51,766 | 50,890 | 52,003 | 49,468 |

2020–21 JOINT **47,403 % contre LAST 57,362 %** (134R200D ; borne −13,781 pp). MARGINS 46,588, SIGNED48,022, COCHANGE47,612 ; témoins ROT51,766, REV50,890, OLDER52,003. JOINT diffère du témoin rotation sur 656/731 codes, de REV588/731, OLDER658/731 ; mais borne vs rotation−8,899 pp, inversion−7,985 pp, bloc disjoint−8,593 pp. 45 codes vus TRAIN, 3 TEST inédits sur 60 réalisables pour JOINT, donc il ne s'agit pas seulement d'un manque de couverture. Les mêmes dimensions de JOINT, ROT et REV ne donnent aucun avantage pour la vraie contemporanéité. En 2019, témoin ROT54,362 a une faible borne positive contre LAST (+0,496 pp), pas JOINT49,409 ; échec récent. PRICE-CHANGES2018 55,659 juste au-dessus de LAST55,632 mais borne−5,786. Ne pas retuner.

Contrôles : 65 536 couples exhaustifs, 116 préfixes, 60/240 codes JOINT/ROT/REV atteignables avec le dernier signe, 12/12 BA LAST/COUNT8 exactement reprises du parent, deux replays JSON identiques 6932 et 7044 ms. L'échange de mots conserve c,d (pas nécessairement dernier signe). Les invariants incluent cochange ≤7 et parité ; aucun label dans le token. OLDER disjoint i−15..i−8 en indices d'expansion, pas indépendant des prix antérieurs au sens statistique. 72 scores, 12 reprises et 60 nouveaux. Aucun usage de 2022–26, aucun export par origine et aucune promotion.
