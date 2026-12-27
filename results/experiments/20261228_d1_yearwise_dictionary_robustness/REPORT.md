# Dictionnaires annuels et consensus de cellules J+1

[Protocole préalable](PROTOCOL.md), `dd9307de450de4b55b9a05ccdd86ad71fc6bc426`. 108 ajustements/rejeux (tables annuelles réutilisées), 9 fixtures de duplication, comparaisons des replis exactes, deux sorties identiques. Six fenêtres exploratoires, même cible.

| TEST | Grammaire | POOLED | EQUAL | MEDIAN | RECENT | CONSENSUS | CONTROL-PAST | Activateurs consensus / impair |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | LAST | 44,059 % | 44,059 % | 55,941 % | 55,941 % | 44,059 % | 44,059 % | 0/0 |
| 2015–2015 | BAG | 55,986 % | 55,986 % | 55,986 % | 55,970 % | 52,081 % | 44,059 % | 239/0 |
| 2015–2015 | WORD | 46,101 % | 48,179 % | 50,488 % | 50,427 % | 44,059 % | 44,059 % | 0/0 |
| 2016–2016 | LAST | 53,068 % | 53,068 % | 53,068 % | 53,068 % | 53,068 % | 53,068 % | 0/0 |
| 2016–2016 | BAG | 55,110 % | 54,231 % | 54,872 % | 53,993 % | 54,817 % | 53,068 % | 282/0 |
| 2016–2016 | WORD | 55,110 % | 52,701 % | 51,822 % | 51,603 % | 53,068 % | 53,068 % | 0/0 |
| 2017–2017 | LAST | 46,597 % | 46,597 % | 46,597 % | 46,597 % | 46,597 % | 46,597 % | 0/0 |
| 2017–2017 | BAG | 47,288 % | 47,288 % | 47,288 % | 50,389 % | 47,903 % | 46,597 % | 303/0 |
| 2017–2017 | WORD | 51,238 % | 51,207 % | 53,125 % | 51,020 % | 46,597 % | 46,597 % | 0/0 |
| 2018–2018 | LAST | 55,632 % | 55,632 % | 55,632 % | 44,368 % | 55,632 % | 55,632 % | 0/0 |
| 2018–2018 | BAG | 47,965 % | 48,692 % | 48,692 % | 48,549 % | 55,306 % | 55,617 % | 126/118 |
| 2018–2018 | WORD | 51,689 % | 50,883 % | 50,114 % | 47,426 % | 55,373 % | 55,632 % | 3/0 |
| 2019–2019 | LAST | 51,005 % | 51,005 % | 51,005 % | 51,005 % | 51,005 % | 51,005 % | 0/0 |
| 2019–2019 | BAG | 53,794 % | 53,794 % | 53,794 % | 47,252 % | 52,452 % | 50,672 % | 26/128 |
| 2019–2019 | WORD | 56,640 % | 53,100 % | 50,705 % | 48,117 % | 51,005 % | 51,005 % | 0/0 |
| 2020–2021 | LAST | 57,362 % | 57,362 % | 57,362 % | 57,362 % | 57,362 % | 57,362 % | 0/0 |
| 2020–2021 | BAG | 50,398 % | 50,398 % | 50,398 % | 50,398 % | 56,617 % | 53,952 % | 32/278 |
| 2020–2021 | WORD | 49,830 % | 48,764 % | 48,813 % | 48,059 % | 57,187 % | 57,362 % | 3/0 |

**L'unanimité annuelle ne valide pas de correction.** LAST-CONSENSUS n'a aucune cellule active dans les six fenêtres, reproduit LAST-POOLED ; les associations par année se contredisent. WORD-CONSENSUS n'active que trois origines en 2018, trois en 2020/21, aucune ailleurs ; la règle ne convient pas à l'alphabet fin et au support disponible. Le consensus BAG 2020/21 active 32/731 origines, modifie 27 choix : 56,617 % vs LAST 57,362 %, borne −1,996 pp ; témoin années impaires 53,952 % (147 choix changés). Les tables annuelles EQUAL/MEDIAN/RECENT BAG reproduisent le score POOLED 50,398 dans la dernière fenêtre ; ce n'est pas le repère LAST. WORD annualisé n'améliore pas POOLED WORD. En 2015, médiane/dernière année de LAST inversent les 365 décisions, et dépassent un LAST faible, pas une information indépendante. WORD-MEDIAN fait 53,125 en 2017, borne positive contre LAST faible, puis 48,813 en 2020/21. Pas de transport.

Une majorité ou unanimité robuste d'états n'est pas garantie par l'ajout d'années, et une abstention de correction conserve le témoin sans preuve d'apport. L'exemple ne démontre ni stabilité générale ni impossibilité de nouveaux états. Le seuil 5/3 années est déclaré avant et n'est pas retuné. [Code](run.js) et [agrégats](metrics.json), CSV Bitstamp tronqué, empreinte FNV et grille contrôlées. TWIN gelé non apparié, réserve fermée, aucun prix, poids ajusté, cas individuel ni ordre publié. Pas de promotion.
