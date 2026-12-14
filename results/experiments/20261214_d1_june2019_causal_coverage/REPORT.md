# J+1 : juin 2019 ajouterait 27 origines appariées, pas 30

Bitstamp BTC/USD M1 fournit **30/30** fenêtres propres. La source REST ETH/USDT sur juin, après la marge d'une heure et le rejet de la bougie partielle, en fournit **27/30**, toutes appariables. Compter la simple présence d’une ouverture horaire en donnerait 28 et accepterait à tort le **8 juin 00 UTC**. Avec zéro marge le calcul en admet 28 valides plutôt que 27, mais cela ne démontre ni l'arrivage instantané ni la possibilité d'assouplir la règle. Les premières origines manquent aussi d'historique de mai dans le mois isolé.

Ce décompte ne rend pas encore les 27 cas admissibles à TRAIN du modèle combinant ZIP et API : aucun alignement des deux routes n’a encore été confirmé. Il ne consulte pas de labels ni de cibles BTC et ne promeut pas le signal. Empreintes présentes et horloge en UTC dans `check.py`.
