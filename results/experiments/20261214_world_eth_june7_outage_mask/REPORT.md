# WORLD : durée nominale et continuité de cotation diffèrent pendant la panne

[Binance annonce une suspension](https://www.binance.com/en/support/announcement/detail/360029308091) à partir de **20 h UTC le 7 juin 2019**, puis une [reprise prévue à 22 h 15](https://www.binance.com/en/support/announcement/detail/360029309971), après une panne de disque. Les pages affichent des publications à 20 h 51 et 21 h 41, distinctes de la fenêtre annoncée. Dans les données REST de juin :

- **20 h** : durée nominale et nombre d’échanges non nul, alors que toute l'heure recoupe l'intervalle annoncé. L'heure exacte de l'arrêt ne se déduit donc pas de cet avis et de cette bougie agrégée.
- **21 h** : clôture à **21:13:13.540 UTC**, nombre d'échanges nul.
- **22 h** : durée nominale, nombre d'échanges non nul ; les quinze premières minutes recoupent la suspension annoncée.
- **19 h et 23 h** : durées nominales, nombres non nuls, hors fenêtre annoncée.

Exclure les trois bougies 20/21/22 plutôt que la seule durée anormale ne change pas la couverture à J+1 : **27/30 fenêtres** au sein du mois avec la marge d'une heure. Le candidat ne peut toutefois pas assimiler une bougie de 60 minutes à une cotation continue. Contrôle de provenance, pas d'inférence sur heures d'exécutions individuelles, zéro donnée réservée ni prix republié.
