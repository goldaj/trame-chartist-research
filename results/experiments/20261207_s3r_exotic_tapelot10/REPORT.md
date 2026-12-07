# H1-326 TAPELOT10 : qualification des 8 août et 12 septembre 2019

[Protocole figé](../../../research/s3r_exotic/PROTOCOL_326_TAPELOT10.md) · [Outil](../../../research/s3r_exotic/tapelot10_h1_326.py) · [Mesures](metrics.json)

Les deux archives Binance BTCUSDT du TRAIN ont passé le contrôle SHA-256 et reproduit exactement les neuf champs des bougies de chacune des 48 heures. Aucun agrégat ou identifiant source manquant. Écart de signe entre rafales strictes et permutation inversée des tuples intra-minute : 3/24 puis 9/24 heures ; tester reste nécessaire, ce n’est pas un score prédictif. Deux lectures locales donnent des métriques identiques.

Cumul : 23 journées sources (552 h), 20 dans le calendrier (16 TRAIN, 4 MONITOR), jusqu’à 368 origines TRAIN et 92 MONITOR avec la marge d’une heure. 75,49 MiB de ZIP transférés avec succès. Aucun entraînement et aucune réserve ouverte. Prochaines dates déjà fixées : 14 novembre puis 12 décembre 2019 ; revue du budget à 96 MiB sans augmenter les plafonds.
