# VALID — oracle d'abord : 97,50 % à J+1, mais où se cache le sélecteur ?

Le [registre](registry.json) a été gelé avant lecture du pilote. Un bras principal par dossier compatible, seuils et références identiques, sans variante forgée à partir des réponses ni ajout d'une paire de prédictions opposées. Sur 274 dossiers H+1 et 244 J+1, quatre et trois duplications exactes de décisions ont été éliminées. Les 270 et 241 bras admis restent des runs, pas autant de mécanismes indépendants ou individuellement certifiés prospectifs.

| Précision équilibrée sur la cohorte historique complète | H+1 (43 800 origines) | J+1 (1 826 origines) |
|---|---:|---:|
| CUT / TWIN | 55,714 % | 54,521 % |
| Vote majoritaire de tous les bras, départage vers le repère | 55,726 % | 53,826 % |
| Meilleur bras unique, choisi après coup | 55,763 % | 54,817 % |
| Meilleur bras par année, choisi après coup | 56,062 % | 57,377 % |
| Meilleur bras par mois, choisi après coup | 57,276 % | 67,479 % |
| **Arbitre parfait à chaque origine, connaissant la réponse** | **92,649 %** | **97,500 %** |
| Témoin de désaccord déplacé, médiane du même oracle | 92,002 % | 97,322 % |

À H+1, 16 094 erreurs du repère sur 19 396 sont réparables dans ce menu et 3 302 sont communes à tous les bras. À J+1 : 790/836 et 46 erreurs communes. En ordre préétabli par identifiant, l'oracle des 64 premiers bras affiche 65,702 % H+1 et 88,439 % J+1. Élargir le menu change donc beaucoup le plafond, pas le score du vote. Le contrôle `repère + son opposé` donne toujours 100 % et est **exclu** ; une probabilité conditionnelle ne se déduit pas de cette construction.

Le témoin déplace conjointement le masque de différence par strates année × heure/jour × signe du repère : il conserve la largeur du champ de désaccord sans la même coïncidence avec les erreurs. Son bandeau descriptif [91,866 ; 92,156] % à H+1 et [96,779 ; 97,805] % à J+1 n'est pas une p-valeur. Le petit avantage H+1 signale un recouvrement imparfait mais plus ciblé qu'un masque aléatoire sous ce témoin, pas un routeur disponible à t. Le plafond J+1 est presque entièrement reproductible par un désaccord au même volume ; le fameux 97,50 % ne prouve donc pas que les modèles sachent reconnaître **quand** chacun a raison.

**Étape suivante du seul volet VALID :** regrouper les branches par famille et tester combien d'erreurs chacune corrige *en plus* des autres, face au même budget de branches. Mesurer les plafonds avec un changement d'expert limité (dont jour/semaine à H+1, semaine/mois à J+1), puis tester un sélecteur entraîné uniquement sur résultats déjà clos dans des plis chronologiques séparés. Sortir du menu les candidats dont le protocole n'atteste pas l'information à l'origine. Un test neuf et sa borne restent obligatoires pour toute confirmation. Les années 2022–26 n'ont pas été ouvertes.

Reproduction : `python valid_oracle_manifest.py` permet de vérifier le registre sur les sorties historiques autorisées ; `python valid_oracle_first_frozen_pool.py registry.json` rejoue les agrégats. Les sorties privées ni les seuils choisis avec les réponses ne sont publiés.
