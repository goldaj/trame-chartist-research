# Retour préquentiel sur la nouveauté du suffixe J+1

Préenregistré avant calcul ([protocole](PROTOCOL.md), commit 45d3c1eac7f0905e0df687f9b7f2bbfdeb38a92f). Deux relectures strictement identiques, 36/36 BA gelées exactes par rapport au lot parent ; 1 024 fixtures et 10 240 préfixes, compte des mises à jour exact dans chaque bras. 108 évaluations, dont 36 rejeux gelés (72 bras/fenêtres nouveaux).

| DEV | Famille | FIX | ONLINE | DELAY |
|---|---|---:|---:|---:|
| 2015 | LAST | 44,059 % | 44,059 % | 44,059 % |
| 2015 | COUNT8 | 54,607 % | 57,435 % | 57,435 % |
| 2015 | NOVEL | 48,896 % | 50,739 % | 50,457 % |
| 2015 | BAG | 44,325 % | 41,930 % | 41,381 % |
| 2015 | JOINT | 49,178 % | 50,539 % | 50,539 % |
| 2015 | GAP | 49,162 % | 50,008 % | 49,459 % |
| 2016 | LAST | 46,932 % | 48,718 % | 48,315 % |
| 2016 | COUNT8 | 55,256 % | 55,256 % | 55,256 % |
| 2016 | NOVEL | 51,621 % | 52,262 % | 52,262 % |
| 2016 | BAG | 49,908 % | 48,040 % | 48,443 % |
| 2016 | JOINT | 51,868 % | 52,106 % | 52,106 % |
| 2016 | GAP | 52,189 % | 52,189 % | 52,189 % |
| 2017 | LAST | 46,597 % | 48,133 % | 47,795 % |
| 2017 | COUNT8 | 49,180 % | 49,256 % | 48,811 % |
| 2017 | NOVEL | 47,319 % | 46,981 % | 46,981 % |
| 2017 | BAG | 47,297 % | 48,988 % | 49,326 % |
| 2017 | JOINT | 47,089 % | 46,643 % | 46,643 % |
| 2017 | GAP | 47,764 % | 47,427 % | 47,427 % |
| 2018 | LAST | 44,368 % | 49,022 % | 48,775 % |
| 2018 | COUNT8 | 50,620 % | 52,069 % | 52,080 % |
| 2018 | NOVEL | 48,917 % | 49,329 % | 48,770 % |
| 2018 | BAG | 44,648 % | 47,842 % | 47,294 % |
| 2018 | JOINT | 49,455 % | 49,060 % | 48,512 % |
| 2018 | GAP | 49,186 % | 49,650 % | 49,371 % |
| 2019 | LAST | 51,005 % | 51,005 % | 51,005 % |
| 2019 | COUNT8 | 50,506 % | 50,506 % | 50,506 % |
| 2019 | NOVEL | 50,059 % | 51,372 % | 51,106 % |
| 2019 | BAG | 51,271 % | 51,271 % | 51,271 % |
| 2019 | JOINT | 50,059 % | 51,256 % | 50,708 % |
| 2019 | GAP | 49,793 % | 52,270 % | 52,270 % |
| 2020–2021 | LAST | 57,362 % | 57,362 % | 57,362 % |
| 2020–2021 | COUNT8 | 51,966 % | 52,818 % | 52,943 % |
| 2020–2021 | NOVEL | 52,248 % | 54,647 % | 54,647 % |
| 2020–2021 | BAG | 56,761 % | 57,411 % | 57,411 % |
| 2020–2021 | JOINT | 51,947 % | 54,647 % | 54,647 % |
| 2020–2021 | GAP | 53,054 % | 55,201 % | 55,327 % |

## Résultat et limites

- **Le feedback réel améliore les grammaires faibles sur la fenêtre récente** : NOVEL 54,647 % vs 52,248 % FIX (43R20H, +2,399 pp, borne descriptive +0,610 pp), JOINT 54,647 % vs 51,947 % (45R20H, +2,700 pp, borne +0,822 pp), GAP 55,201 % vs 53,054 % (41R20H, borne +0,254 pp). BAG 57,411 % vs 56,761 % (6R2H, borne +0,005 pp, marge ténue). C'est une amélioration par rapport à leur propre gelé, pas une preuve indépendante de performance.
- NOVEL et JOINT retardés d'une bougie supplémentaire ont exactement la même BA que les versions fraîches ; le contraste frais/retard n'établit pas l'utilité de la dernière réponse immédiate. GAP-DELAY fait même 55,327 %. Le bénéfice peut tenir au cumul des labels et au recalage lent, non à une nouvelle grammaire.
- LAST-FIX/ONLINE/DELAY 57,362 % sur la même fenêtre. BAG-ONLINE 57,411 % ne donne que +0,049 pp contre LAST-ONLINE, borne −0,490 pp. NOVEL et JOINT restent sous LAST et COUNT8 n'établit pas d'avantage robuste face à LAST. En 2015 NOVEL-ONLINE améliore son FIX (borne +0,011 pp) mais reste sous COUNT8-ONLINE 57,435 %. Aucun transport probant face aux meilleures références.
- Les 108 évaluations comprennent 36 contrôles déjà connus. Les fenêtres sont exploratoires et le test n'est pas corrigé pour la multiplicité ; la réserve 2022–26 reste fermée. Compter la prochaine réponse seulement après observation, et ne jamais tirer une conclusion de 60 % ou de trading de ces scores.

[Code](run.js) · [Agrégats](metrics.json). Aucun cours ou prévision individuelle publié.
