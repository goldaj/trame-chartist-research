# Binance USD-M : une autre archive d’intérêt ouvert avant 2022

Sept dates fixes sondées dans la [collection officielle](https://github.com/binance/binance-public-data/), marché BTCUSDT perpétuel USD-M. Décembre 2019 et mars 2020 renvoient 404. Cinq dates à partir de septembre 2020 renvoient un ZIP dont le SHA-256 concorde avec le fichier officiel. **1 439 timestamps distincts** : quatre jours à 288 points de cinq minutes, et 287 points le 31 décembre 2021.

- Les deux premiers fichiers présents ont chacun 288 doublons strictement identiques, sans conflit de valeur. Ne pas compter les doublons comme une hausse de cadence.
- Le 31 décembre 2021 conserve l'intérêt ouvert, mais les **quatre ratios** observés ailleurs sont absents sur toute la journée. Il y a également un trou métrique de cinq minutes. Conserver masques indépendants par variable et par date.
- `create_time` ne documente pas la première réception. Le fichier quotidien publié après coup ne prouve pas l'heure historique de disponibilité du flux, encore moins la causalité du dernier point. Qualifier horloge et continuité avant fit, et conserver distincts USD-M, BitMEX inverse et BTC/USD au comptant.

Rejouer `python audit.py cache` puis `python duplicates.py cache/*.zip`. Les scripts bornent la taille et la date, vérifient les checksums et ne redistribuent aucune valeur individuelle. Aucun résultat de prédiction.

## Extension : borne de couverture et conditions d'utilisation

Les fichiers quotidiens USD-M des **1er et 31 juillet, 1er et 31 août 2020** renvoient tous 404, y compris le jour précédant le premier fichier présent vérifié (1er septembre). Sondage par les URLs officielles bornées, sans inventaire non documenté ni requête de réserve. Ce n'est pas une preuve d'absence à toute date plus ancienne. Pour reproduire la sonde, substituer ces quatre dates à la constante `dates` dans `audit.py`.

Attribution : **Binance Vision**, collection de données publiques. Les statistiques dérivées de cette collection sont communes aux rapports de qualification et restent sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) selon les [conditions Vision](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Recherche TRAME non commerciale, non productive : aucune archive redistribuée, aucune intégration commerciale, diffusion de signaux rémunérée ou exécution d'ordres. Ne pas exporter données ni modèle issu de ces données vers le bot. Cette notice ne change pas la licence du code TRAME indépendant.
