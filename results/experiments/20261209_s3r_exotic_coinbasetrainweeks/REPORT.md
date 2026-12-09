# H1-892 · COINBASETRAINWEEKS

**Les deux historiques à la minute ne donnent pas les mêmes fenêtres exploitables.** Les 13 nouveaux fichiers miroir et les deux réponses H1 natives sont obtenus (environ 423 Kio), plus une journée de 2015 réutilisée sur empreinte. Les deux semaines et leurs dates ont été fixées avant l’acquisition. Aucune journée complète en minutes *positives* dans ce lot.

| Semaine UTC | Minutes Coinbase négociées / 10 080 | Origines avec clôtures H1 natives sur les deux places | 30 min positives, Coinbase / Bitstamp / intersection | 5 min positives, intersection |
|---|---:|---:|---:|---:|
| 20 juillet 2015 | 9 045 (89,7 %) | 146 | 32 / 3 / **0** | 20 |
| 7 novembre 2016 | 9 892 (98,1 %) | 167 | 119 / 5 / **3** | 39 |

En 2016, les 110 H1 entièrement réagrégées et présentes côté natif concordent sur les cinq champs ; en 2015, 12 seulement sont comparables, dont au moins une heure avec discordance d’ouverture, de plus bas ou de volume. Une H1 totalement réagrégée apparaît sans H1 native admissible. Aucun des six fragments minute chevauchant deux jours de la semaine 2015 ne contient exclusivement des minutes négociées ; les six passent en 2016. H1-889 portait sur une courte fenêtre de 2015 et n’excluait pas cette discordance hors fenêtre. Conserver les données 2015 à part et qualifier cette discordance avant de les inclure dans un TRAIN commun.

La contrainte « chaque minute doit être négociée » est un contrôle strict, pas une preuve que les minutes manquantes sont perdues ni une obligation pour un futur encodage qui traite explicitement l’inactivité. Les 3 origines communes en 30 min et 59 en 5 min dans ce pilote ne permettent pas d’ajuster le modèle comparatif. Prochaine vérification utile : séparer créneaux présents à volume nul et bougies absentes, vérifier une fenêtre M1 native pour l’heure discordante, puis définir l’admissibilité avant tout élargissement.

[Protocole avant acquisition](PROTOCOL.md) · [Code](../../../research/token_grammar/coinbasetrainweeks_h1_892.py) · [Agrégats et empreintes](metrics.json). Deux audits identiques du cache. DuckDB 1.4.3 et parseurs H1-889. Aucun modèle, nouveau score, accès à la réserve ou publication des cours. Depuis la racine : `python research/token_grammar/coinbasetrainweeks_h1_892.py audit CACHE /tmp/trame-cbtrain.json`.
