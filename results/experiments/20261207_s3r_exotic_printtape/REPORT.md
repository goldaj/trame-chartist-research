# H1-300 PRINTTAPE : une journée complète de transactions agrégées 2019

[Protocole](../../../research/s3r_exotic/PROTOCOL_300_PRINTTAPE.md), gelé à `80e827a88beffcd53de869f825966f04b8aa5442`. Le ZIP officiel Binance spot BTC/USDT au 1er janvier 2019 a été vérifié contre PRINTCLOCK, 2 358 529 octets compressés (11 130 241 décodés). Une requête, un membre CSV, aucune extraction. Empreinte `ae158a6eff5368388da371cd12e9379ed56c837f7c0ce0375d01b76dbbcbfae5`.

**145 484 lignes agrégées, 1 440 minutes sur 1 440 et 24 heures sur 24 présentes**, aucun trou ou chevauchement observé dans les identifiants source entre lignes consécutives, aucune inversion de temps, et 27 881 paires successives partagent la même milliseconde (19,16 % des paires). Les 72 061 lignes dont l’acheteur est marqueur maker ne représentent ni la part de volume ni le nombre d’ordres. Les identifiants d'agrégats sont continus sur le fichier, ce n'est pas une garantie d'exhaustivité externe.

Un futur capteur peut comparer taille de lots et rafales signées aux seuls volumes de bougies. Cette journée ne suffit pas à entraîner direction à H+1. L’horodatage est celui de l’échange, pas de réception : éviter les événements limitrophes, prévoir des témoins avec heure de décalage et mesurer la couverture sur des jours choisis avant inspection. Ne pas utiliser ces chiffres comme preuve de décalage mesuré ou d’avantage directionnel.

`python -m research.s3r_exotic.printtape_h1_300 --out exotic300` ; deux replays de la même archive donnent les mêmes agrégats, fixtures de dates, identifiants et domaines passées. Aucun ZIP ou prix brut publié, aucun fit, aucun accès 2022–26.
