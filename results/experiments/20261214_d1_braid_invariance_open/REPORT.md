# J+1 · Garder TWIN quand la tresse reste ouverte porte le score à 58,598 %

Sur les **365 mêmes jours 2021**, le filtre pondéré ancré à zéro atteint **58,598 %**, contre **55,698 %** pour TWIN, soit **+2,901 points**. L'intervalle exploratoire par rééchantillonnage de mois UTC reste **[−1,49 ; +7,32] points** : écart intéressant à répliquer, pas un gain confirmé. Le critère de 60 % n'est pas atteint.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Tresse pondérée et centrée (rejeu du pilote) | 57,475 % | 0,246353 | 34 / 27 |
| Tresse pondérée ancrée à zéro | 58,598 % | 0,246268 | 34 / 23 |
| Signe fermé, non pondéré, ancré à zéro | 58,317 % | 0,243526 | 34 / 24 |

Le pilote centré déplaçait la probabilité des **154 jours ouverts** et y ajoutait trois erreurs, sans en réparer une seule. Les deux bras ancrés gardent **exactement** la probabilité TWIN sur ces 154 jours. Par rapport au pilote, la baisse nette de quatre dégâts pour le pondéré inclut les trois dégâts ouverts retirés et un de moins à l'intérieur. Le masque simple reste à une correction nette du pondéré et donne un meilleur Brier, donc le temps de fermeture n'est pas un pouvoir explicatif établi.

Apprentissage sur les mêmes 363 cibles 2020, causalité UTC et assertions de rejeu conformes. Séparer ces diagnostics sur un lot déjà vu d'une réplication sur une autre année exploratoire, préenregistrée et entraînée sur des années strictement antérieures. Pas de nouveau réglage sur 2021, ni prix ou résultats par cas publiés, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
