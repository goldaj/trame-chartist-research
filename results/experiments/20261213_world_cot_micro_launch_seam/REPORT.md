# WORLD — Micro BTC : l’agrégation naïve inverse réellement le signe en mai 2021

### Provenance et horloge
La [notification CME](https://www.cmegroup.com/notices/ser/2021/03/SER-8746.html) fixe le début de cotation au 3 mai. L'[édition Legacy sur positions du 11 mai](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/deacmesf051121.htm) confirme le code 133742 et 5 203 contrats ouverts. Elle indique +2 238 depuis le 4 mai, donc **2 965** ce jour-là par reconstruction. Mais l’édition du 4 mai n’a pas pu être ouverte ; ni sa publication, ni son contenu d’époque ne sont ainsi attestés. Le TFF du 11 mai n’a pas non plus été ouvert ; le [TFF du 18 mai](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf051821.htm) indique l’écart au 11 et fournit la première ligne TFF directement vérifiée ici. Legacy « non commercial » et TFF « fonds à effet de levier » ne sont pas la même catégorie. N’utiliser aucun chiffre reconstruit avant la disponibilité de l’édition qui le contient.

### Impact sur le token
Exemple sur les deux premières dates TFF directement vérifiées, [18 mai](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf051821.htm) et [25 mai](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf052521.htm) : le net des fonds à effet de levier, standard plus micro, **change de signe** selon l’unité.

| Positions du | Net standard / micro en contrats | Open interest standard / micro | Net divisé par OI, compte brut | Net divisé par OI, pondéré en BTC |
|---|---:|---:|---:|---:|
| 18 mai | −2 821 / +8 062 | 9 160 / 32 865 | +12,47 % | −27,09 % |
| 25 mai | −3 487 / +6 167 | 8 893 / 37 049 | +5,83 % | −34,91 % |

Calcul : `(5*net_standard + 0.1*net_micro)/(5*oi_standard + 0.1*oi_micro)`. Deux dates ne donnent pas une fréquence d’inversion. Pour des positions juste avant/après lancement, publier quatre états distincts : non coté, coté mais bulletin non vérifié, présence Legacy seule attestée, présence TFF attestée. Un témoin « micro seul » reste pertinent mais ne remplace pas le total ajusté. Pas d’heure de première réception ni de prévision directionnelle établie, aucune cible ou réserve lue.