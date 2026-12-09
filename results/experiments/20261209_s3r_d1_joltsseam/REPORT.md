# D1-676 · JOLTSSEAM — corpus prêt à joindre à l'heure réelle de diffusion

[Novembre 2016](https://www.bls.gov/news.release/archives/jolts_01102017.htm) et [décembre 2016](https://www.bls.gov/news.release/archives/jolts_02072017.htm) ont paru les 10 janvier et 7 février 2017, à 15 h UTC. Ils rejoignent l'évaluation, pas TRAIN. Le corpus contient **82 éditions originales consécutives**, 22 diffusées avant 2017, 60 diffusées en 2017–21 ; aucun mois d'observation manquant de janvier 2015 à octobre 2021 dans ce périmètre.

La règle annuelle retire 7 révisions : 20 éditions avec révision ordinaire pré-2017 et 55 ensuite. Dans ces 55 éditions, **88/108 révisions de niveau non nulles** ne changent pas le taux affiché ; 110 possibilités avant retrait des deux révisions nulles. Ne jamais confondre 108 changements de série avec 108 annonces indépendantes.

- Les clés `first_d1_utc` et `first_h1_utc` arrondissent **strictement après** l'heure nominale d'annonce, pas après le dernier jour du mois observé. Les heures exactes doivent encore subir un témoin +1 h (H1) ou +1 j (D1).
- Pour un pilote frugal, ajuster seulement sur les 20 annonces ordinaires pré-2017, comparer variation de taux et révision de niveau relatif à TWIN aux mêmes 55 origines. Montrer aussi le score global avec repli et préciser le très faible support. Ne pas répéter chaque annonce en centaines de lignes pour la significativité.
- Les recalages annuels sont conservés sans variable de révision ordinaire. Ne pas remplacer un précédent en révisant rétroactivement le token publié.

`corpus.json` contient liens BLS et références des sept blobs parents. `python check_corpus.py` vérifie la chronologie, les 82 mois et le comptage des révisions sans données de marché. Pas de BTC lu ni de réserve ouverte, ni aucun modèle à cette étape.
