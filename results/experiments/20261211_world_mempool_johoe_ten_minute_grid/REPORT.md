# Le niveau dix minutes réduit de 80 % les réponses du pilote

Les trois fenêtres de six heures précédentes rendent **36 lignes chacune**, au lieu de **179–180** avec i=5. Les 18 origines restent couvertes à moins de 15 minutes avec la marge d’arrivée de 60 s ; aucune ne l’est à moins de deux minutes. L’âge maximum est 599 secondes au lieu de 119.

Le [code public du serveur](https://github.com/jhoenicke/mempool/blob/master/web/queue/db.php) arrondit la demande au niveau inférieur parmi 1, 2, 10, 60, 360 et 1 440 minutes. Il peut aussi augmenter l’intervalle demandé pour les grandes fenêtres. Cela explique les deux minutes observées pour i=5 et suggère de conserver une requête bornée et un contrôle de résolution effectif. Utiliser dix minutes comme série de travail plus légère et deux minutes comme comparaison de fraîcheur sur petit support, sans supposer un avantage prédictif. Aucun score BTC.
