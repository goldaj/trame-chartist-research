# GRAM · Le token monde attend-il vraiment une nouvelle observation de chaque voix ?

Une observation a une date économique, une date connue et un numéro de révision. Traiter ensemble toutes les arrivées au même instant ; conserver le dernier couple (observation, révision) par voix. **La version conjointe ferme un token quand les deux voix ont publié une nouvelle observation depuis la dernière fermeture.** Une révision peut actualiser le champ d'une observation, mais ne recharge pas l'horloge de fraîcheur. Pas d'alignement rétroactif ni de valeur zéro pour la voix absente.

## Synthétique

Dès la première fixture, la deuxième voix révise son observation en 4 et publie sa vraie nouvelle observation en 6. La fermeture correcte est 6 ; compter les révisions comme observations produit une fermeture parasite à 4. Sur le simulateur modérément asynchrone, **858 fermetures** strictes, contre **1 107** en comptant les révisions et **2 685** à la cadence de la voix rapide avec contexte de la plus lente. 270 dates du calendrier « révisions » ne sont pas des dates strictes ; ne pas assimiler cette différence à une nouvelle observation. La voix rapide arrive première dans tous les cas de la fixture aléatoire : la colonne d'ordre ne discrimine rien dans ce régime, ce n'est pas un gain prédictif.

Sorties invariantes à l'ordre dans les lots simultanés et aux troncatures de disponibilité vérifiées. En rejeu, comparer mêmes origines et trois témoins : données du marché seul, champ lent dans le token sans attendre une nouvelle publication (âge et masques explicites), et barrière de fraîcheur. Un indicateur trimestriel ne doit pas geler le flux horaire ; dans le token monde préférer les deux étages, émissions marché et changement d'état macro. Aucun fit sur BTC.

[Code](../../../research/trame_parallel/gram_async_world_refresh_barrier.py) · [Métriques](metrics.json). Deux replays identiques.
