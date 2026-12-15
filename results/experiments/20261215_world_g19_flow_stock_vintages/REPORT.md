# WORLD : mélanger deux éditions G.19 fausse le crédit américain

Le [rapport de la Fed du 5 novembre 2021](https://www.federalreserve.gov/releases/g19/20211105/default.htm) publie les chiffres de septembre, et [l’édition du 7 décembre](https://www.federalreserve.gov/releases/g19/20211207/) les révise en publiant octobre. Les chiffres ci-dessous sont les flux mensuels désaisonnalisés, en milliards de dollars, calculés en divisant par 12 les flux au rythme annuel imprimés dans les éditions.

| Série | Septembre annoncé en novembre | Septembre révisé en décembre | Différence de stocks avec les deux éditions mélangées | Octobre annoncé en décembre |
|---|---:|---:|---:|---:|
| Total | +29,92 | +27,83 | +26,50 | +16,90 |
| Renouvelable | +9,83 | +9,76 | +10,40 | +6,58 |
| Non renouvelable | +20,08 | +18,06 | +16,20 | +10,32 |

Le piège est visible sur le renouvelable : le **stock** de septembre est révisé à la hausse de 0,5 Md$, mais son **flux** baisse légèrement, car le stock précédent est lui aussi révisé. Mélanger le nouveau septembre et l’ancien août affiche au contraire un flux plus fort. Sur le total, la croissance annualisée de septembre est révisée de 8,3 à 7,7 %, sans changer de signe. Les différences de stocks dans une même édition réconcilient ici les flux à 0,084 Md$ près ; la note 4 de la Fed exclut des flux certaines ruptures techniques du stock, donc ce rapprochement ponctuel n’est pas une identité générale.

Dates de première édition observée à **36/37 jours** après fin de mois, révision de septembre connue 32 jours après le premier communiqué. Ni niveau de crédit, ni prévision, ni disponibilité à l’heure exacte déduits d’une date de référence. Garder colonnes stock, flux, taux et version séparées. Pas de score marché ni accès à la réserve.

[Protocole](PROTOCOL.md), [arithmétique reproductible](check.js) (`node check.js`), [métriques](metrics.json).
