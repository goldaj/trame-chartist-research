# Masques de régime simples et cadence des corrections J+1

**Résultat négatif.** 114 évaluations (19 × six fenêtres), deux replays identiques. Ce n'est pas le rejeu du masque historique propre à D1-1121/1123 : c'est un test de la possibilité d'obtenir un régime à partir de statistiques simples, en corrigeant LAST par COUNT8. Seuil base TRAIN fixé au tiers inférieur de l'année de calibration, quatre champs indépendamment comparés avec 7/14/28 jours de retard. Réserve 2022–26 fermée.

| Période | LAST | COUNT8 | VOL (couverture) | DISP (couverture) | DOM | DRIFT | CALENDAR |
|---|---:|---:|---|---|---:|---:|---:|
| 2015–2015 | 44.059% | 55.274% | 48.494% (180/365) | 49.010% (179/365) | 49.558% | 50.572% | 49.925% |
| 2016–2016 | 46.932% | 54.954% | 48.407% (231/366) | 48.727% (241/366) | 47.353% | 48.416% | 49.496% |
| 2017–2017 | 46.597% | 49.180% | 46.597% (0/365) | 47.073% (8/365) | 46.967% | 45.568% | 46.214% |
| 2018–2018 | 55.632% | 51.347% | 55.806% (145/365) | 56.096% (133/365) | 55.310% | 55.463% | 53.397% |
| 2019–2019 | 48.995% | 50.239% | 47.348% (187/365) | 47.880% (190/365) | 49.044% | 50.373% | 49.925% |
| 2020–2021 | 57.362% | 52.992% | 56.259% (132/731) | 56.133% (139/731) | 56.106% | 55.122% | 55.827% |

Fait notable : en 2017, le seuil VOL calibré en 2016 ne sélectionne **aucune des 365 dates** et DISP seulement 8. En 2016, les mêmes règles sélectionnent 231/366 et 241/366 ; en 2020–21 132/731 et 139/731. Une fréquence du tiers en calibration ne garantit donc pas une fréquence du tiers dans un autre régime. Couverture et activation effective ne sont pas la même chose : les métriques séparent les masques et les changements de décision.

- 2015, DISP-LAG14 54,195 %, vs LAST44,059 (72 réparations/36 dommages, borne +5,412 pp), mais vs COUNT8 55,274 (borne −5,461). Les retards ne sont pas des gains validés.
- 2018, VOL-LAG7 56,396 vs LAST55,632 (borne −1,366), supérieur au masque immédiat 55,806. 2020–21, meilleur descriptif DOM-LAG14 57,062 %, inférieur à LAST57,362, borne −2,508. DRIFT immédiat55,122, 13 réparations/32 dommages malgré 187 dates actives et CALENDAR55,827.
- Aucun bras conditionnel n'a de borne positive commune contre LAST et COUNT8 sur aucune fenêtre. Pas de preuve qu'une correction à la date courante soit supérieure aux décalages ; les plafonds de couverture sont distincts du choix de contenu de token. Prochaine hypothèse : seuils glissants calculés uniquement sur dates antérieures avec fréquence de calibration fixée, afin de contrôler l'effondrement de support. Comparer les masques à fréquence comparable, pas rechercher des maxima de DEV.

[Préenregistrement](PREREGISTRATION.md) · [Code](run.js) · [Métriques](metrics.json). Tous les retards sont publiés ; aucune prédiction individuelle ni donnée brute.
