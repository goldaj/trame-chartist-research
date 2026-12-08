# H1-532 ORDERWITNESS

Une bougie horaire peut dire que deux barrières ont été touchées, sans dire laquelle en premier. Sur 3 586 heures qui réconcilient le nombre d'échanges, 3 583 ont un préfixe horaire valide et des minutes actives reproduisant exactement le OHLC de l'heure. Les barrières sont fixées avant l'heure : clôture de l'heure précédente ± la moitié de son amplitude. Aucun conflit OHLC dans ce lot.

- **324/3 583 heures (9,04 %)** : ouverture entre les deux barrières, deux touches, ordre indéterminé sur le seul OHLC horaire.
- **323/324 (99,69 %)** : l'ordre devient lisible avec les bougies minute qui portent des échanges, 175 bas d'abord et 148 haut d'abord. Une première minute reste ambiguë, sans réinterprétation après coup.
- **Clôtures minute seules :** égalité de côté avec les extrema dans 218 des 323 cas résolus, côté opposé dans 90 (27,86 %), et aucune touche détectée dans 15 (4,64 %).

Le token récupère ici une information d'ordre, non une capacité de prévision. Il ne faut imputer ni côté ni instant précis à l'intérieur d'une minute ambiguë, et les archives ne prouvent aucun temps de réception. Ne pas augmenter le nombre de variantes de seuil avec le même lot. Pour un futur modèle, geler un corpus plus large avec grille complète, comparer les témoins à âge et couverture identiques et garder la cible CUT inchangée. Aucun label, score ou fit dans cet audit.

[Protocole avant examen](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/orderwitness_h1.py). Voir [schéma des archives Binance](https://github.com/binance/binance-public-data#klines) et [cadre sur la perte d'information des bougies](https://arxiv.org/abs/1412.5558). Fixtures et deux sorties identiques. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD python research/token_grammar/orderwitness_h1.py exotic532/a`, répéter avec `exotic532/b`.
