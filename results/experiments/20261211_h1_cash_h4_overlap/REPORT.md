# H+1 · Un H4 fixe UTC ne voit pas le même fragment de séance après le passage à l’heure d’été

Cas de l’action Nasdaq en [séance régulière 09 h 30–16 h New York](https://www.nasdaq.com/market-activity), indépendamment des heures du CFD. Comparer un bloc 16 h–20 h UTC et les quatre heures qui suivent l’ouverture (09 h 30–13 h 30 locales). [Fixture](h4_clock.cjs) :

| Séance | Début du H4 fixe après ouverture | Minutes communes / 240 | Origines horaires où seul le bloc ancré est clos strictement avant |
|---|---:|---:|---:|
| 12 mars 2021 | 90 min | 150 (62,5 %) | 19 h et 20 h UTC |
| 15 mars 2021 | 150 min | 90 (37,5 %) | 18 h, 19 h et 20 h UTC |
| 24 décembre 2020 | Clôture anticipée à 13 h New York | Aucun H4 complet dans les deux bras | — |

L'[avis historique Nasdaq](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2020-85) documente la fermeture anticipée. Les origines ci-dessus supposent une disponibilité immédiate à la clôture et une règle stricte `clôture < origine` ; elles ne certifient pas ce délai fournisseur. Les deux agrégations sont des bras distincts. Pour mesurer l'effet de découpage, restreindre le comparatif directionnel aux origines où **les deux** sont disponibles, puis seulement dans un résultat séparé mesurer l’écart de couverture. Pas de remplissage d’un morceau de séance, aucune donnée de marché ni score.
