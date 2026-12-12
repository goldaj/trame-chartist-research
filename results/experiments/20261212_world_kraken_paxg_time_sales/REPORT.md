# WORLD : Kraken a coté PAXG pendant une maintenance spot Binance

[Protocole](PROTOCOL.md) · [Code](check.py). Kraken a [annoncé PAXG/USD au comptant dès octobre 2019](https://blog.kraken.com/news/omisego-pax-gold-trading). Le [point d’accès aux transactions historiques](https://support.kraken.com/articles/advanced-api-faq) est distinct de son API de bougies, qui ne conserve que les plus récentes. La sonde a demandé 100 transactions à partir du début de chacune des deux [fenêtres publiques de maintenance Binance](../20261212_world_binance_synchronous_archive_gaps/REPORT.md).

- **29 septembre 2021, 07:00–09:00 UTC** : la page traverse la fin de fenêtre et contient **27 transactions PAXG/USD**, au moins une dans chacune des deux heures. Empreinte de la réponse : `5d3c7eac3aade44982cc1a11ad82762417acfe0c940a3fb987d70cfdef30cb55`.
- **13 août 2021** : `URLError`, pas d’observation ni de conclusion quant à la couverture.

Ce point prouve l’existence d’activité sur une autre place, **pas** que ses bougies reconstituent celles de Binance PAXG/USDT. Pour une nouvelle variante, tester sur support apparié le passage USD/USDT, le changement de liquidité, les trous du flux et la date réelle de mise à disposition. Ne pas remplacer rétrospectivement les paquets du modèle gelé. Une page historique n’atteste pas le délai d’arrivée en direct. Aucun prix, compte, ordre, score ni réserve.
