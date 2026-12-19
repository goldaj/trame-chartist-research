# BTC en PAXG : la cote directe et le ratio ne donnent pas toujours le même signe
[Protocole](PROTOCOL.md) · [Code](gate.py) · [Agrégats](aggregate.json) · [annonce Binance de cotation](https://www.binance.com/fr/support/announcement/detail/a8971e79c00f4350b1ab27c449e1f049). Binance annonce PAXG/BTC le 26 août 2020 à 12 h UTC, puis PAXG/USDT le 28 août à 12 h UTC. Pas de valeur rétropolée avant la cotation.

Les trois archives d’octobre 2020 donnent **31 clôtures communes**, sans trou ni volume nul journalier, empreintes vérifiées. On compare **BTCUSDT/PAXGUSDT** à **1/PAXGBTC**, même marché de référence pour les trois séries mais carnets et échanges de clôture distincts. L'écart absolu médian est **12,20 points de base**, maximum **45,91**.

| Comparaison de directions (30 transitions) | Signes différents |
|---|---:|
| Ratio synthétique vs cote directe | **5/30 (16,67 %)** |
| Ratio synthétique vs BTC/USDT | 4/30 |
| Cote directe vs BTC/USDT | 5/30 |

Aucune égalité de signe nulle. Ce test ne permet pas de substituer la cote synthétique à la directe comme une cible identique. Pour les prévisions BTC/USD, utiliser éventuellement le ratio **comme entrée** sur des dates appariées, sans réétiqueter les observations. Si l’on veut une cible BTC/PAXG, fixer explicitement la convention directe ou synthétique et comparer séparément. PAXG ne vaut pas historique de l’or au comptant, et USDT n’est pas USD. L'asynchronisme des derniers échanges peut contribuer aux écarts, sans être démontré ici.

Rejeu `python gate.py` dans le dossier des trois archives et des trois fichiers CHECKSUM ; deux sorties identiques. Aucun modèle, score, arbitrage ou accès à la réserve.
