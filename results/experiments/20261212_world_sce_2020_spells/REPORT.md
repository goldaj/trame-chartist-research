# SCE 1 an : neuf éditions, sept blocs du niveau publié

Suite du [protocole gelé](PROTOCOL.md). Médiane d’inflation attendue à un an, au dixième de point tel que publié. Ce n’est ni le CPI passé ni un taux de marché. Dates de communiqués Fed de New York vérifiées ; l’heure exacte n’est pas supposée.

| Enquête | Communiqué original | Niveau (%) |
|---|---|---:|
| 2020-04 | [2020-05-11](https://www.newyorkfed.org/newsevents/news/research/2020/20200511) | 2.6 |
| 2020-05 | [2020-06-08](https://www.newyorkfed.org/newsevents/news/research/2020/20200608) | 3.0 |
| 2020-06 | [2020-07-13](https://www.newyorkfed.org/newsevents/news/research/2020/20200713) | 2.7 |
| 2020-07 | [2020-08-10](https://www.newyorkfed.org/newsevents/news/research/2020/20200810) | 2.9 |
| 2020-08 | [2020-09-14](https://www.newyorkfed.org/newsevents/news/research/2020/20200914) | 3.0 |
| 2020-09 | [2020-10-13](https://www.newyorkfed.org/newsevents/news/research/2020/20201013) | 3.0 |
| 2020-10 | [2020-11-09](https://www.newyorkfed.org/newsevents/news/research/2020/20201109) | 2.8 |
| 2020-11 | [2020-12-14](https://www.newyorkfed.org/newsevents/news/research/2020/20201214) | 3.0 |
| 2020-12 | [2021-01-11](https://www.newyorkfed.org/newsevents/news/research/2021/20210111) | 3.0 |

**Résultat.** 2/8 transitions ne changent pas le niveau publié (25 %). Il y a 7 blocs contigus et 5 valeurs distinctes. Les 245 dates calendaires entre le lendemain du premier communiqué et le lendemain du dernier (borne exclue) ne créent pas autant d’observations macro indépendantes. Par exemple, les éditions du 14 septembre et du 13 octobre 2020 laissent le niveau à 3,0 % : l’âge de l’édition repart à zéro en octobre, pas l’âge de ce bloc du niveau. Le bloc dure 56 jours jusqu’au changement observable suivant, sur le calendrier préspécifié. En janvier, même distinction après l’édition du 11, mais pas de prolongation chiffrée hors du lot vérifié.

Reproduction : parcourir les valeurs par date, compter une transition si deux valeurs adjacentes diffèrent ; sommer les écarts en jours de calendrier local entre communiqués consécutifs. La conversion UTC utilise `America/New_York` au lendemain à 00:00 (transition DST incluse), plutôt qu’un décalage UTC constant. Les plateaux valent à la précision publique, pas une preuve d’égalité des chiffres non arrondis. Aucun ajustement ni score BTC ; neuf éditions seules ne justifient pas de fit. Étendre les communiqués originaux avant le témoin nominal seul et le témoin à deux âges, en gardant le TIPS 10 ans distinct et la réserve fermée.
