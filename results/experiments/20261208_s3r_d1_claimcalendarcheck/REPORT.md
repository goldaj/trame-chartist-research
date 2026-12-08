# D1-531 · CLAIMCALENDARCHECK

Le [calendrier de disponibilité/révision ALFRED, release 180](https://alfred.stlouisfed.org/release/downloaddates?rid=180) est un manifeste candidat, pas une liste de publications DOL. Sur les **12 dates hors jeudi** contrôlées : sept premières pages officielles avec embargo, une date dans un index officiel seulement, quatre indéterminées. Les sept preuves horaires sont des mercredis à 08 h 30 Eastern. Avec marge 1 h, les candidats H1 sont à 14 h UTC en juillet (EDT) et 15 h UTC pour les éditions EST du lot ; D1 au lendemain 00 h UTC. Dates de bureau d’archives et heures d’embargo ne prouvent pas réception historique.

- 20170324 : indéterminée.
- [20171122](https://www.dol.gov/newsroom/releases?page=370) : date index DOL, première page non confirmée.
- 20171124 : indéterminée.
- 20180918 : indéterminée.
- [20181121](https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/20181882.pdf#page=1) : PDF OPA, embargo UTC 13:30.
- 20181123 : indéterminée.
- [20190703](https://oui.doleta.gov/press/2019/070319.pdf#page=1) : PDF ETA, embargo UTC 12:30.
- [20191127](https://oui.doleta.gov/press/2019/112719.pdf#page=1) : PDF ETA, embargo UTC 13:30.
- [20201125](https://oui.doleta.gov/press/2020/112520.pdf#page=1) : PDF ETA, embargo UTC 13:30.
- [20201223](https://oui.doleta.gov/press/2020/122320.pdf#page=1) : PDF ETA, embargo UTC 13:30.
- [20211110](https://oui.doleta.gov/press/2021/111021.pdf#page=1) : PDF ETA, embargo UTC 13:30.
- [20211124](https://oui.doleta.gov/press/2021/112421.pdf#page=1) : PDF ETA, embargo UTC 13:30.

Le [document marqué corrigé du 23 mars 2017](https://oui.doleta.gov/press/2017/032317.pdf#page=1) a un embargo daté du 23, pas du 24 ; distinguer correction éventuelle d’une nouvelle annonce. Le [20 septembre 2018](https://oui.doleta.gov/press/2018/092018.pdf#page=1) est la parution voisine confirmée du 18. Aucun de ces éléments ne prouve l’absence de bulletin au jour candidat. L’index n'est pas décompté parmi les sept. Prochaine étape : exploiter les dates ordinaires 2019 comme cohortes de qualification, puis mesurer le chevauchement avec G.17 avant d'ajuster BTC.

Deux replays déterministes : `python -m research.token_grammar.claimcalendarcheck_d1`. Aucun fit ; réserve fermée. [Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/claimcalendarcheck_d1.py)
