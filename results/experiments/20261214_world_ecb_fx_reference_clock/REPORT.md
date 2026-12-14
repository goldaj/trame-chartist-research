# Taux de référence BCE : le marché mesuré et la diffusion ont deux horloges

[Protocole](PROTOCOL.md) · [Code](check.js) · [Grille simulée](clock.json)

La [BCE](https://www.ecb.europa.eu/press/pr/date/2015/html/pr151207.en.html) a déplacé l’heure indicative de diffusion de 14 h 30 à 16 h locales le 1er juillet 2016, sans déplacer l’instant de marché de 14 h 15. Le [compte rendu FXCG de février](https://www.ecb.europa.eu/paym/groups/pdf/fxcg/2016/0218/2016-02-18_summary.pdf) précise que l’heure locale suit CET/CEST. Les originaux [30 juin](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/06/20160630.pdf) et [1er juillet](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/07/20160701.pdf) attestent les dates, **pas** une heure de réception.

| Édition attestée | Instant de marché UTC | Publication nominale UTC | Première origine H+1 nominale | Première origine avec marge d’une heure |
|---|---:|---:|---:|---:|
| 30 juin | 12 h 15 | vers 12 h 30 | 13 h | 14 h |
| 1er juillet | 12 h 15 | vers 14 h | 14 h | 15 h |

Le 1er juillet, joindre à l’heure observée ou laisser l’ancien horaire activerait le bloc dès 13 h UTC, une origine avant le nominal et deux avant la règle prudente. L’activation à 15 h est un scénario avec marge, non une preuve de réception. Pour un H+1 réellement démontré, il faut un horodatage contemporain de diffusion ou de capture ; en son absence, retenir la date d’édition attestée et le prochain minuit UTC pour un témoin conservateur, en contrôlant les jours de fermeture séparément.

Ce taux est un repère macro à publication différée : ne pas le recoller à la [cible EUR/USD bid de HistData](../20261214_world_eurusd_source_qualification/REPORT.md), laquelle repose sur des observations de marché et une ancre 16 h New York. Aucun score, aucun cours recopié, aucune réserve.
