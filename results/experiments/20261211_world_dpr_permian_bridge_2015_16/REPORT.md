# WORLD — Continuité Permian de l’automne 2015 à 2016

Deux relectures identiques. **Huit pages sur neuf** dans ce bloc, d’[octobre 2015](https://www.eia.gov/petroleum/drilling/archive/2015/10/) à [mai 2016](https://www.eia.gov/petroleum/drilling/archive/2016/05/). Sept pages sont nouvelles dans l’inventaire et mai est le raccord. Septembre 2015 n’a pas donné de réponse HTTP, sans preuve d’absence. Avec le bloc suivant, la série d’origine couvre **15 éditions consécutives**, jusqu’en décembre 2016.

Dans le bloc nouvellement vérifié, trois mois sur sept sont révisés entre éditions consécutives. Le cas de mars 2016 répète le contre-exemple de 2016 : la variation mensuelle imprimée change de signe sans changement de l’estimation du même mois. Le futur signal de révision ne peut donc pas être remplacé par le signe du delta. Garder la date de parution comme horloge d’observation avec retard conservateur, pas la date du mois cible.

Reproduction : `PYTHONPATH=. python research/trame_parallel/world_dpr_permian_bridge_2015_16.py --fetch` puis sans option. Pas de modèle ni de niveaux d’origine republiés.
