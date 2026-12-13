# Synthèse transversale · rapports 1801–1950

150 rapports lus et fichés, [0138](0138.md) à [0152](0152.md), sur l’instantané `9a36794b858a3a8cb605e88c2f3aa98447f4b132`. Cette tranche documente surtout des expériences de structure ; les backtests de recoupement ci-dessous sont identifiés séparément et ne sont pas ajoutés au compteur. Précisions équilibrées historiques. La réserve n’est pas ouverte.

## 1. Beaucoup de nouveautés sont des changements de représentation, pas des mécanismes distincts

- Identités démontrées : arbre de médiants = grille non uniforme à capacité égale ([0149](0149.md), 1911) ; parseur AB/ABA = longueurs de plages alternées et parité passée ([0147](0147.md), 1899) ; quatre champs de TWOPARSE = deux bornes par orientation et présence ([0152](0152.md), 1944). On ne gagne rien à réentraîner deux fois la même fonction.
- Impossibilité à éprouver avant apprentissage : deux pivots miroirs stricts ne peuvent fermer ensemble à quatre rangs ([0146](0146.md), 1890) ; une règle Simpson stricte à cellules positives est inatteignable en 18 observations, même avant d’imposer les contraintes d’une chaîne de directions ([0150](0150.md), 1929).
- Contre-exemple transféré : le [joint Pareto total](../../../results/experiments/20261213_gram_pareto_join_state/REPORT.md) a la même sortie avec des records par axe et un bit sur 897 462 préfixes synthétiques, avec preuve. Le [joint partiel](../../../results/experiments/20261213_gram_pareto_partial_join/REPORT.md) casse cette identité, mais ne ferme que sur 1,09 % des mots courts 4×4. Une représentation réellement distincte est nécessaire pour tester le mécanisme, pas suffisante pour lui donner de la puissance statistique.

## 2. Couverture, déplacement de frontière et décisions sont trois comptages différents

- Le troisième départ de synchronie n’est ici qu’un filtre, le quatrième retarde réellement 736 coupures ([0140](0140.md)). Le pavage disjoint supprime 258 fermetures et n’en retarde aucune ([0151](0151.md), 1939). ROUTESHAPE conserve la distribution des durées sous bruit tout en déplaçant les frontières sur toutes les suites binaires face à l’alternance ([0150](0150.md), 1926). Ni un même histogramme des durées, ni un très grand nombre de différences de sortie ne caractérise le gain.
- Recoupement marché : [FORMCUBE H+1](../../../results/experiments/20261213_h1_formcube_open_mass/REPORT.md) change la représentation sur 52,2 % des fenêtres, mais donne 55,520 %, en dessous de l’ablation sans ordre (55,563 %) et de CUT (55,714 %). [J+1](../../../results/experiments/20261213_d1_formcube_open_hours/REPORT.md) est également négatif.
- Le [courant J+1](../../../results/experiments/20261213_d1_cyclic_current/REPORT.md) diffère de sa permutation sur 71,4 % des jours ; à modèle fixe, son [ablation](../../../results/experiments/20261213_valid_d1_cycle_inference_ablation/REPORT.md) n’identifie que 5 corrections et 9 dégradations parmi 1 826 jours. Ce fort écart représentation/décision est un résultat, pas un paradoxe : le décodeur peut attribuer très peu de poids au champ.

## 3. Mieux séparer l’effet d’un champ continu de la règle qui le certifie

- Les rapports d’aire conservent le même instant et le même histogramme, tout en séparant géométrie et temps d’attente ([0151](0151.md), 1931–1932, [0152](0152.md), 1942). À l’inverse, « toutes les suppressions gardent une explication » ne veut pas dire « elles gardent toutes la même explication » ([0148](0148.md), 1905). Une représentation plus riche ne suffit pas à isoler l’effet du certificat.
- Exemple marché : le [choc contigu J+1](../../../results/experiments/20261213_d1_contiguous_shock_certificate/REPORT.md) bat son témoin permuté en valeur nominale, pas TWIN. [La ventilation](../../../results/experiments/20261213_valid_d1_contiguous_shock_attribution/REPORT.md) place 97 % du gain contre permutation sur les jours où le certificat est **inchangé** ; cela ne démontre pas un effet causal de la marge, mais réfute une lecture simpliste « les nouvelles frontières ont produit le gain ». [H+1](../../../results/experiments/20261213_h1_contiguous_shock_margin/REPORT.md) sépare ensuite marge et certificat et ne bat ni CUT ni son témoin.
- Les certificats d’effacement ne sont pas ordonnés par « longueur de panne » ([0150](0150.md), 1930). La robustesse à une heure isolée, à une paire contiguë et à une paire quelconque sont donc trois notions distinctes. Ne pas les mélanger en un unique indice de robustesse sans tester ce qu’il efface.

## Conséquence pour la recherche du plafond

Avant ajustement, joindre au protocole un **témoin mécaniste court**, un test d’existence du déclencheur avec l’alphabet réellement utilisé et quatre compteurs : support, vraies frontières déplacées, décisions différentes, erreurs du repère corrigées nettes par classe. Sur le même lot et la même horloge, comparer frontière seule, champ seul, union des deux et, si possible, neutralisation du champ sans réajuster. L’objet à rechercher ensuite n’est pas un énième écart dans les mots, mais une source ou un mécanisme qui corrige des erreurs **nouvelles** du repère et ne remplace pas simplement des bons choix. Un écart synthétique réussit le précontrôle ; seul un gain apparié puis indépendant peut démontrer un progrès prédictif.

Pas de démonstration à 60 % dans cette tranche. On continue la lecture au rang 1951 et les tests en parallèle.
