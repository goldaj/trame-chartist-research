# Intérêt ouvert Binance : horloge de valorisation corroborée sur trois dates

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes](metrics.json)

Sur **843 observations** de trois jours ordinaires en 2020/2021, le quotient valeur/quantité de l’intérêt ouvert correspond au prix de marquage de la bougie qui **se termine** à l’heure inscrite dans le fichier, à 1 point de base près pour **811 sur 843 (96,20 %)**. L’erreur médiane à cet alignement est nulle à la précision d’arrondi les trois jours. Un décalage d’une bougie dans l’un ou l’autre sens dégrade nettement la correspondance.

| Jour UTC | Points communs | À ±1 pb, sans décalage | Erreur médiane à −5 / 0 / +5 min |
|---|---:|---:|---:|
| 17 oct. 2020 | 281 | 97,86 % | 3,51 / ≈0 / 3,55 pb |
| 17 avr. 2021 | 281 | 93,24 % | 10,04 / ≈0 / 10,29 pb |
| 17 juil. 2021 | 281 | 97,51 % | 8,08 / ≈0 / 8,08 pb |

**Qualité d’archive.** Les deux premières journées contenaient deux copies strictement identiques de chaque ligne (576 au lieu de 288). Le contrôle strict s’est arrêté avant toute comparaison d’offset ; une correction déterministe retire 288 doublons chaque jour après vérification de toutes les colonnes, avec arrêt sur tout conflit. Le troisième jour ne contient pas de doublon. Aucune valeur n’est comblée. Date, produit, clôtures et SHA-256 sont vérifiés dans la comparaison.

Cela corrobore une convention de **valorisation** sur ces trois jours. Cela ne date ni l’arrivée de la métrique chez un client, ni la première publication des fichiers, ni un éventuel recalcul. Les unités exactes, la couverture hors échantillon et les éventuelles révisions ne sont pas prouvées. L’[issue de provenance publique](https://github.com/binance/binance-public-data/issues/509) distingue précisément ces questions. Aucun backtest BTC ici. Un prochain essai exploratoire devra annoncer à l’avance la convention et une marge de disponibilité conservatrice, puis comparer une mesure de quantité à un témoin volume/volatilité. Pas d’accès à la réserve 2022–2026.

Rejouer `python3 run.py <dossier archives>` avec `metrics-YYYY-MM-DD.zip` et `markPriceKlines-YYYY-MM-DD.zip` et leurs fichiers `.CHECKSUM`.
