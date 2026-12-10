# WORLD · Le S&P 500 daté ne donne pas encore son millésime

La [série FRED SP500](https://fred.stlouisfed.org/series/SP500) fournit bien les dates de clôture. Mais à requête ALFRED identique, les millésimes du **19 et 23 mars 2020** renvoient **404 pour SP500** et **200 pour VIXCLS**. Ce n’est donc pas une panne générale sur ces deux essais. Ce résultat ne prouve pas l’absence de tout millésime SP500 via toutes les voies. Il ne faut ni assimiler la copie actuelle à la première publication ni déduire une heure de disponibilité d’un millésime daté. Voir la [documentation ALFRED des dates de millésime](https://alfred.stlouisfed.org/help/downloaddata).

Rejouer les quatre requêtes : `sh research/trame_parallel/world_sp500_vintage.sh /tmp/alfred-sp500`. Résultats HTTP constatés, non garantis à une date future. Aucun prix, fit ou cas BTC publié.
