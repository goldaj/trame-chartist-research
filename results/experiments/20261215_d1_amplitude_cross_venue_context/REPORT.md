# J+1 — Le contexte à deux places ne reproduit pas le gain horaire d’amplitude

| Brier ordonné marginal (plus bas = mieux) | 181 jours, S1 2021 | 184 jours, S2 2021 |
|---|---:|---:|
| Fréquence simple 90 j | **0,20086** | **0,19708** |
| Contexte Bitstamp BTC/USD | 0,20468 | 0,20186 |
| Contexte Binance BTC/USDT | 0,20473 | 0,20211 |
| Contexte Binance retardé de 7 jours | 0,20361 | 0,19804 |
| Moyenne fixe Bitstamp–Binance | 0,20466 | 0,20180 |

La moyenne dégrade la perte de près de **1,89 % / 2,39 %** vis-à-vis de la fréquence simple. Binance seul est moins bon sur les deux lots, y compris selon les IC mensuels (borne haute <0 du gain vs simple). La très légère différence entre mélange et Bitstamp seul est incertaine dans les deux sens. La log-loss de tous les modèles avec contexte est également moins bonne. Les deux places donnent le même état **350 jours sur 365**, peu de diversité en plus.

On ne compare ici que des variations de borne à borne à minuit UTC avec une journée de garde ; aucune interprétation d’activité intrajournalière. Les deux marchés suivent BTC et leurs périodes ne sont pas indépendantes. Cette piste ne justifie ni recombinaison optimisée du même lot ni changement du sens TWIN. Précontrôle UTC réussi, troncature causale et empreintes vérifiées, réserve fermée. Rejeu sous verrou D1, un fil : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
