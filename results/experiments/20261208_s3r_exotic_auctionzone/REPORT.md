# H1-461 · AUCTIONZONE : le schéma officiel décrit l’heure, pas son fuseau

Le [schéma XSD du Trésor](https://www.treasurydirect.gov/xsd/Auction_v5_0_0.xsd) définit `ReleaseTime` comme une heure HH:MM ou un champ vide, sans indication de fuseau. Les éditions nominales [du 12 janvier](https://www.treasurydirect.gov/xml/R_20210112_3.xml) et [du 12 juillet 2021](https://www.treasurydirect.gov/xml/R_20210712_4.xml) déclarent toutes deux 13:02 et une clôture compétitive à 13:00 ; leurs ratios et identifiants concordent avec [l’inventaire annuel](../20261208_s3r_d1_auctionyear/REPORT.md). Cela porte à quatre le nombre de résultats XML distincts vérifiés.

La stabilité de l’heure brute en hiver et en été, ainsi que [la clôture usuelle de 13 h ET](https://www.treasurydirect.gov/research-center/history-of-marketable-securities/auctions/auctions-indepth/), rendent l’hypothèse heure de l’Est plausible, sans l’établir pour le champ de diffusion. Ne pas traiter 13:02 comme UTC ou reconstituer une latence de réception. Aucun score BTC ni jointure.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_exotic/auctionzone_h1_461.py), [empreintes et agrégats](metrics.json). Deux répliques identiques. `python research/s3r_exotic/auctionzone_h1_461.py` nécessite les deux XML et le schéma en cache, plus le relevé D1-376. Réserve fermée.
