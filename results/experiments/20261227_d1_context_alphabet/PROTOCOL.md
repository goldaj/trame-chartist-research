# Pilote D1 — une grammaire qui apprend ses propres frontières d'alphabet

Préenregistrement avant acquisition du lot et ajustement, 27 décembre 2026. Exploratoire uniquement. Objectif : tester une représentation conditionnelle du prochain mot sans dépendre des banques CUT/TWIN indisponibles. L'index contient des essais de fenêtres contextuelles, de quantiles et de surprise ; ce pilote ne revendique pas une invention mondiale. Le contraste particulier est un choix supervisé des frontières de quantification par contexte, croisé avec la durée du suffixe, et un contrôle à étiquettes décalées. Pas de nouvelle source d'information.

## Données et cible

Source Git épinglée 17f987a290a2470940c07cc83e5f6fa05072f56a, research/data/reference/btcusd-bitstamp-d1-2012-2026H1.csv, blob a8f2da91cb00fce75117ba5bf000384f240abd56. Lire exclusivement lignes 1–3654 incluses (en-tête et 2012–2021). Vérifier exactement 3653 dates UTC consécutives, clôtures finies positives, première 2012-01-01 et dernière 2021-12-31. Ne jamais lire une ligne ultérieure. Aucun cours, poids, prévision individuelle ni série brute publiés. Le runner reçoit uniquement le CSV tronqué vérifié ; journaliser empreinte de cohortes et d'entrée.

Pour t >= 8 et t+1 disponible, décision après clôture du jour t, cible 1 si close[t+1]>close[t], 0 sinon (égalité classe non-hausse, comptée). TRAIN : date de cible <= 2019-12-31 ; MONITOR déjà exploré : dates de cible 2020-01-01 à 2021-12-31, 731 origines. Réserve 2022–26 fermée. Comparaison agrégée TWIN 56,317% sur 731 jours historique uniquement : absence de vecteur exact interdit une différence appariée ou déclaration de supériorité. Comparaisons appariées entre tous les nouveaux bras.

## Matrice figée

r_t=log(close[t]/close[t-1]). Contexte c=2*[r_(t-2)>0]+[r_(t-1)>0] (4 contextes). Pour d=1,3,8 ou d=8 si les deux signes du contexte sont identiques, sinon d=1, x=log(close[t]/close[t-d])/sqrt(d). Suffixes chevauchants, non un découpage exhaustif. Toutes les lignes utilisent le même support et le même historique disponible (8 jours). Les trois durées fixes sont des témoins, pas des promotions a posteriori.

Pour chacune des 4 durées :

- **FIXE** : deux seuils quantiles TRAIN de x, 1/3 et 2/3 (indice floor(q*(n-1)), comparaisons <=). Trois classes par contexte ; témoin.
- **GLOBAL** : choisir 2 seuils communs dans les 7 quantiles TRAIN q=k/8, k=1..7, parmi les 21 paires ordonnées. Critère : somme de log-vraisemblances négatives des étiquettes TRAIN sous fréquences Laplace +1/+2 par cellule contexte×classe, avec minimum 20 lignes dans chacune des 12 cellules. Égalité : première paire lexicographique ; si aucune paire admissible, FIXE.
- **CONTEXT** : mêmes 7 seuils communs candidats, choisir indépendamment une paire par contexte sur le même critère et minimum 20 par cellule ; repli FIXE du contexte si inadmissible. Budget 4×21, 12 cellules au total.
- **DECALÉ** : même procédure que CONTEXT mais étiquettes TRAIN tournées de 137 indices (wrap), puis estimation des probabilités finales sur vraies étiquettes TRAIN. Contrôle de la sélection des seuils.

Pas de recherche de réglage, autre graine ou ajout de bras après résultats. Tous les bras ont 3 symboles par contexte et même estimation binomiale : p=(positifs+1)/(n+2), classe prédite p>prior TRAIN ; cellule absente : p=prior TRAIN. Références supplémentaires : prior train et persistance du dernier rendement. Une prédiction par origine, aucune abstention. Mesurer balanced accuracy, accuracy, logloss (probabilités brutes, pas calibration de la persistance), répartition par année, changements/réparations/dégradations par rapport au FIXE de même durée, et différence appariée de balanced accuracy (1000 bootstrap circulaires en blocs de 30 jours, graine xorshift32 20261227, même tirages pour chaque contraste, quantile 5%). Les comparaisons multiples sont exploratoires ; aucune promotion, même si seuil nominal dépassé. Montrer les 16 bras, pas seulement le meilleur.

## Qualification avant fit réel

Fixtures : deux contextes différents avec même x peuvent donner des symboles différents (seuils artificiels), deux durées produisent x distinct sur une même fenêtre ; modifier prix futurs et vérifier toutes les features passées identiques ; tester égalité/valeurs extrêmes, absence de contexte, et repli sous min effectif. Fit uniquement TRAIN ; estimation probabiliste et seuil prior verrouillés pendant MONITOR. Vérifier 731 prédictions par bras et absence de données après cutoff. En cas d'échec de source ou assertions, pas d'ajustement marché ; documenter. Une seule exécution déterministe, puis reproduction exacte ; code, résultats complets agrégés, empreintes et limites à conserver. Pas d'ordre, pas d'extrapolation financière.
