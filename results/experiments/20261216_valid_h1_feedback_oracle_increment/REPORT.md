# VALID — À H+1, les mises à jour donnent un choix rétrospectif plus riche, pas un meilleur vote stable

Deux lots complets de 8 760 heures, sans nouvel entraînement de sélection, à partir du [comparatif préquentiel publié](../20261216_h1_three_resolutions_feedback/REPORT.md). CUT reste obligatoire et les seuils natifs sont conservés. Une prévision égale au seuil reste classée non-hausse. BA équilibrée en % :

| Menu | Oracle 2020 | Vote 2020 | Oracle 2021 | Vote 2021 |
|---|---:|---:|---:|---:|
| A : CUT et trois experts retardés | 65,384 | 56,668 | 68,511 | 53,830 |
| B : A + trois experts immédiats | 67,845 | 56,706 | 71,277 | 53,972 |
| C : A + experts figés | 66,471 | 56,794 | 69,008 | 53,737 |
| CUT seul | 56,830 | 56,830 | 53,807 | 53,807 |

Au-delà de A, B corrige 216 puis 242 erreurs si on connaît les réponses, C en corrige 93 puis 43. Les deux ensembles ont 21 puis 18 réparations en commun. L’écart oracle global B–C est +1,375 et +2,269 points (intervalle par mois [0,701 ; 2,131], [1,821 ; 2,744]). La comparaison brute est asymétrique : trois décisions immédiates réellement distinctes s’ajoutent, mais seulement deux figées, le déplacement figé reproduisant CUT.

**Contrôle descriptif après découverte du doublon, sans élire une paire :** les trois sous-menus B à deux ajouts ont chacun six branches comme C. Ils plafonnent entre 66,989 et 67,274 % en 2020 puis entre 70,213 et 70,865 % en 2021. Tous dépassent l’oracle figé ; les votes de ces trois sous-menus sont 56,580–56,836 et 53,854–53,922 %. Aucun résultat robuste de prévision ne découle de cet écart de plafond. Le rétroactif révèle des décisions complémentaires, pas une façon de choisir les bonnes à temps.

Exécution `python check.py feedback.py parent.py loader.py`, scripts épinglés par empreinte. Déduplication exacte annuelle des votes concurrents, repli sur CUT en cas de vote 50/50. Enveloppe d’un oracle à choix par origine, aucun accès réservé ni sortie par cas. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
