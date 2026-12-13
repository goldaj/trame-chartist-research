# Re-franchissements J+1 : l’ordre ne remonte pas quand on le sort de TWIN

Rejeu des 1 826 mêmes jours Bitstamp BTC/USD 2017–21, avec descripteurs arrêtés à 23 h UTC. L'ancien résultat est reproduit : TWIN **54,521 %**, histogramme ajouté **54,571 %**, vraies transitions ajoutées **54,224 %**, transitions mélangées **54,571 %**. Les trois bras autonomes donnent :

| Normalisation TRAIN du bloc autonome | Histogramme | Histogramme + transitions réelles | Histogramme + transitions mélangées |
|---|---:|---:|---:|
| Plancher 1 (Ridge historique) | 51,878 % | 51,682 % | 52,006 % |
| Plancher 0,01 (évite d'éteindre les champs peu variables) | 51,304 % | 49,303 % | 49,946 % |

À échelle historique, les vraies transitions changent **294 décisions** par rapport au témoin mélangé ; à échelle compensée, **389**. Malgré ces écarts, l’ordre ne bat le témoin sur aucun des deux scores globaux, et les IC mensuels des écarts incluent zéro ([−2,26 ; +1,49] et [−2,89 ; +1,68] pp). Ni une faible pondération par TWIN ni la seule échelle n'expliquent donc le résultat négatif de ce test. Tous les bras autonomes ont aussi un Brier plus mauvais que TWIN.

L'oracle qui choisit après coup entre TWIN et chacun des deux modèles autonomes du couple atteint 82,09 % (80,63 % avec compensation). C'est **un chiffre sans pouvoir confirmatoire** : les modèles autonomes changent près de la moitié des décisions et corrigent beaucoup de cas tout en aggravant davantage. À titre d'illustration mathématique, deux prédictions à pile ou face indépendantes permettraient à un oracle de corriger en moyenne les trois quarts des erreurs d'une référence ; ce n’est pas un placebo apparié à ce lot. Ne pas traiter la hauteur de l'oracle comme une percée et ne pas retoucher ce vocabulaire après coup.

[Protocole avant analyse](./PROTOCOL.md), [script](./check.py), [agrégats et SHA](./metrics.json). TWIN, test d'ordre synthétique, invariance à minuit et précontrôle UTC vérifiés. `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python results/experiments/20261213_d1_recross_standalone/check.py` depuis la racine avec inputs et référence pré-2022 épinglés. Aucune réserve ni publication de prévision individuelle.
