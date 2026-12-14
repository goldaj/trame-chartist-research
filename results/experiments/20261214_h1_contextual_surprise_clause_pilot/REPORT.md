# H+1 — la fermeture par surprise ne bat pas le dernier mouvement

Sur **8 757 heures** appariées en 2021, la clause de surprise ferme **277 mots (3,16 %)**. Parmi eux, **246** donnent un signe directionnel ; 31 sont neutres. Les fermetures surviennent 32 fois au septième pas, 68 au huitième et 177 au neuvième. Une frontière contextuelle existe donc sur le marché testé, mais la majorité de ces fermetures coïncident avec la fin de la fenêtre.

| Bras sur les mêmes dates d’activation | BA locale | BA globale avec repli CUT | Réparations / dégâts |
|---|---:|---:|---:|
| CUT | 53,814 % | 55,714 % | — |
| Signe de la clause | 53,818 % | 55,716 % | 66 / 66 |
| Dernier mouvement M5 | 53,840 % | 55,720 % | 70 / 68 |
| Rendement du bloc 45 min | 53,691 % | 55,690 % | 79 / 90 |

La couverture des seuls tokens directionnels est de **124 erreurs CUT**, avec plafond global rétrospectif **55,998 %**. En supposant aussi toute fermeture neutre exploitable, plafond **56,037 %** (141 erreurs). Les intervalles par jours incluent zéro pour les trois bras : par exemple clause **[−0,261 ; +0,250] point** face à CUT. Le témoin simple fait aussi bien à cette couverture, et aucune variante ne passe.

Coupure contrôlée une heure avant la prévision, dernier fichier minute de l’année exclu à la limite du corpus, aucune réserve. Fixtures de réétiquetage et de fermeture préservée par le suffixe valides. Rejeu : `python contextual_surprise_pilot.py input/BTCUSD_bitstamp_1min_2021.csv.gz exotic54/private_predictions.npz`.
