# Token monde — test unitaire des publications partielles BEA

24 décembre 2026. **Protocole avant exécution du test logiciel**, pas de backtest. Trois communiqués 2019 déjà lus ; les valeurs et attentes ci-dessous viennent des sources, et non d'une hypothèse de rendement.

- [1 mars, 19-06](https://www.bea.gov/sites/default/files/2019-03/pi0119.pdf#page=1) à 13h30 UTC : revenu personnel nominal janvier −0,1 %, PCE réel janvier absent.
- [29 mars, 19-13](https://bea.gov/news/2019/personal-income-february-2019-personal-outlays-january-2019) à 12h30 UTC : premier PCE réel janvier +0,1 %, revenu février +0,2 %, PCE réel février absent.
- [29 avril, 19-18](https://www.bea.gov/news/2019/personal-income-and-outlays-march-2019) à 12h30 UTC : PCE réel janvier révisé +0,4 % ; février affiché 0,0 % mais baisse sous 0,1 % dans la prose ; mars +0,7 %. Deux mois nouveaux dans une seule publication.

La disponibilité au plancher de l'embargo est une convention **de fixture**, non une preuve du moment réel de réception. Ne pas ajouter au modèle sans preuve de réception. Clé de version : série, mois observé, numéro de publication ; état disponible / explicitement indisponible / zéro arrondi avec signe documenté / zéro exact dédié. Un événement par bulletin, sans compter les champs comme des publications distinctes.

Test déterministe, aucun téléchargement de données ni marché, aucun apprentissage, aucune réserve. Une seule exécution JavaScript et réplication identique. Pour chaque horizon et chaque paire de publications, calculer le nombre d'origines de grille entre le premier instant strictement après l'embargo du premier bulletin et celui de l'issue qui publie le champ. Attentes définies par le calendrier: 671 heures et 28 jours (janvier absent) ; 744 heures et 31 jours (février absent, ainsi que version janvier révisée prématurément). Aux trois origines horaires post-embargo: vérifier les états de PCE réel janvier/février/mars et les numéros de publication. Vérifier avant publication et au même instant (non admissibles selon règle stricte). Vérifier que le zéro affiché de février n'est pas assimilé à un zéro exact. Comparer à témoin naïf jointure par mois du revenu ou dernière version : risque documentaire, aucun score.

Critère : toutes assertions passent. En cas d'échec, signaler le cas, pas de révision des attentes pour fabriquer le succès. Aucun modèle promu.
