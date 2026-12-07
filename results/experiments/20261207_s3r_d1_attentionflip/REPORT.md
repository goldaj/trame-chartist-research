# D1-316 ATTENTIONFLIP — le ratio de consultation varie selon la langue

[Protocole](../../../research/s3r_d1/PROTOCOL_316_ATTENTIONFLIP.md) · [Code](../../../research/token_grammar/attentionflip_d1.py) · [Mesures](metrics.json) · [Pilote anglais](../20261207_s3r_exotic_attentionpair/REPORT.md)

14 jours appariés par titre et projet en français et anglais. Le ratio de ratios Bitcoin/or français divisé par son équivalent anglais a une médiane **0,577** (quartiles 0,521 et 0,727). La direction d'un jour à l'autre diverge sur **6 des 13** comparaisons. Rien de cela n'établit que la langue cause la différence, que les pages représentent des publics disjoints ou qu'elles prédisent BTC. Contrôler plus tard renvois, composition du trafic et disponibilité, avec une page neutre et la rotation de langue comme témoins.

Deux appels sur l'[API documentée](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/examples/page-metrics.html) et cache anglais réutilisé. Quatre vérifications, lecture au niveau journalier, deux sorties identiques. Aucun fit, prix ni réserve.
