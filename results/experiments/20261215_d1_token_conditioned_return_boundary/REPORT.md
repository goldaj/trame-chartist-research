# J+1 · Le dernier jeton change la découpe, mais pas dans la bonne direction

Le dernier signe fermé permet d’anticiper irrévocablement la règle du prochain fragment, sans regarder son déroulement. La mémoire change les frontières par rapport au seuil fixe **246 jours sur 366** en 2020 et **247 sur 364** en 2021. Malgré cette différence structurelle, la direction est moins bien prédite, surtout en 2021.

| Bras | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Rendements récapitulés | 54,72 % | 55,85 % |
| Seuil conditionné par les jetons précédents | 55,10 % | 51,49 % |
| Seuil fixe de 2 | 55,10 % | 53,71 % |
| Alternance mécanique 2/3 | 57,85 % | 52,32 % |

Le candidat à mémoire corrige 7 décisions et en dégrade 23 en 2021, écart −4,35 pp à TWIN (IC95 % par mois −7,48 à −1,35). Son Brier 2021 est légèrement meilleur que TWIN, mais la prédiction du sens est nettement moins bonne. Le meilleur témoin 2020 ne se reproduit pas en 2021. Cette règle précise n’est pas retenue; ne pas en conclure que toute grammaire dynamique est inutile.

[Protocole](PROTOCOL.md) fixé au commit `693e7832155c15f0c479e51fd39cc8d65ad8c667`. 1 092 cas TRAIN 2017–19, couverture complète des deux lots. Un premier lancement gardait par erreur le filtre 2019 du lecteur repris; rejeté, le script vérifie maintenant le retour au périmètre prévu avant publication. Contrôle UTC et fixtures de changement au même suffixe, non-réécriture du passé, lacune et mutation t réussis. Rejeu CPU : `python check.py <archive-Bitstamp> <TWIN> ../20261215_h1_cross_venue_close_shape/check.py ../20261215_d1_trade_size_vote/check.py`. [Scores et empreintes](metrics.json), [code](check.py). Réserve fermée.