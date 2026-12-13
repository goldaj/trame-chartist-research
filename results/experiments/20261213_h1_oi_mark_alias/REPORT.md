# H+1 — la valorisation de l’intérêt ouvert recopie presque le mark sur ce lot

[Protocole avant collecte](PROTOCOL.md) · [Repli horaire avant calcul](HOURLY_FALLBACK.md) · [Code](replay_hour.py) · [Agrégats](metrics.json) · [Données Binance](https://github.com/binance/binance-public-data/blob/master/python/download-futures-markPriceKlines.py)

Les deux voies M1 publiques (hôte Binance et objet public d’archive) ont expiré sans fichier ni checksum. **Aucun résultat minute ni COIN-M.** La comparaison de repli utilise des ZIP officiels déjà vérifiés : métriques BTCUSDT du 1er novembre 2021 et mark H1 de novembre, lecture du 1er seulement. Le proxy est valeur d’intérêt ouvert / quantité au point horaire ; on compare le changement du ratio au mark dont la fin de barre précède strictement ce point.

| Témoin sur 21 changements horaires | Corrélation | Signes concordants | Erreur absolue médiane |
|---|---:|---:|---:|
| Dernier mark clos | **0,999991** | **21/21** | **0,00 pb** |
| Mark vieux d'une heure de plus | −0,136 | 10/21 | 86,22 pb |

Le dernier mark est à **0,01 pb près dans 19/21** cas ; erreur maximale **1,40 pb**. La valeur de l’intérêt ouvert ne doit donc pas compter comme un vote indépendant du prix sur ce lot : le ratio de valorisation est pratiquement le mark précédent. La quantité brute et le prix peuvent être étudiés séparément. Cela ne démontre ni la formule interne du producteur, ni une disponibilité en temps réel, ni une conclusion analogue pour COIN-M ou d'autres dates. Deux replays exacts. Aucun score BTC ni réserve. Agrégats sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) selon les [conditions Binance Vision](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md).