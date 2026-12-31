# J+1 · Toutes les paires autour des neutres

Le poids des neutres entre toutes les paires discordantes, y compris au-delà des voisins consécutifs, n'améliore pas le sens. SIDE récent 53,317 % (parent adjacent 52,808 % descriptivement), contre LAST 57,362 %, COUNT8 52,992 %, rotation fixe 53,541 %. 139 réparations et163 dommages (47/89 non-hausse,92/74 hausse), bornes −8,069 points LAST, −3,747 COUNT, −2,649 permutation brute, −1,486 rotation fixe. 731/731 double soutien, plafonnement à LAST. Le score SIDE gagne 0,509 point par rapport au parent déjà lu, non une comparaison indépendante. 61 codes distincts du témoin conservant la neutralité,37 décisions distinctes,18 réparations19 dommages.

| DEV | Jours | LAST | COUNT8 | IMPULSE | PERM | FIXED | PERSIST | PERM | FIXED | SIDE | PERM | FIXED |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44.059 | 55.274 | 47.486 | 44.893 | 46.156 | 53.698 | 49.859 | 52.454 | 46.355 | 48.329 | 48.542 |
| 2016 | 366 | 46.932 | 54.954 | 51.026 | 47.894 | 48.077 | 51.264 | 52.894 | 54.332 | 51.786 | 50.962 | 50.687 |
| 2017 | 365 | 53.403 | 49.180 | 52.449 | 50.375 | 55.214 | 46.752 | 43.802 | 46.661 | 49.332 | 54.446 | 45.767 |
| 2018 | 365 | 55.632 | 51.347 | 52.669 | 53.824 | 54.340 | 51.494 | 51.599 | 51.805 | 53.777 | 48.531 | 51.853 |
| 2019 | 365 | 48.995 | 50.239 | 51.222 | 49.712 | 51.438 | 48.878 | 46.936 | 47.679 | 52.072 | 50.141 | 52.137 |
| 2020–21 | 731 | 57.362 | 52.992 | 50.792 | 50.486 | 49.128 | 49.367 | 51.328 | 48.080 | 53.317 | 52.762 | 53.541 |

7/54 bornes positives LAST,0 COUNT et conjointes. 1/18 vrai bras bat la rotation fixe en borne (SIDE2017, sous LAST),1/18 bat permutation brute (SIDE2018, sous LAST) ; zéro bat les deux. Maximum BA55,214 % placebo IMPULSE-FIXED2017, plafond maximal59,269 % SIDE2018. Aucun 60 %. Ne pas interpréter le poids comme durée : un même neutre peut contribuer plusieurs fois.

[Protocole avant fit](PROTOCOL.md), `059eceb97c288e0543ae97cc01a9738f84e84235`, [code](check.js), [agrégats](metrics.json). 12/12 scores LAST/COUNT8 parents, 6 561 fixtures, distinctions contre rotation fixe 986/840/772 et contre permutation brute 2114/2026/1690,116 préfixes, doubles reprises 4,360/4,340 s, FNV `4b9e6b4093604975`. 66 évaluations/rejeux,54 nouvelles configurations/fenêtres (18 véritables,36 témoins), pas de nouvel alphabet. Source D1 Bitstamp qualifiée, réserve fermée, aucun prix ou décision unitaire.
