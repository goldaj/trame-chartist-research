# J+1 · Grammaire de relations d'intervalles et fermeture triangulaire
Préenregistrement exploratoire du 27 décembre 2026 avant calcul. Inspiration : algèbre qualitative des intervalles de [Allen (1983)](https://cse.unl.edu/~choueiry/Documents/Allen-CACM1983.pdf) appliquée ici aux intervalles **de prix**, pas au temps intrabougie. Les études NESTSPAN/NESTFORK/INTERVALTENSE portaient sur l'inclusion/largeur, pas ce contraste de fermeture triangulaire. Ne pas prétendre que le marché révèle l'ordre réel des extrêmes.

Source Bitstamp D1 déjà vérifiée, blob a8f2da91cb00fce75117ba5bf000384f240abd56 au commit 17f987a290a2470940c07cc83e5f6fa05072f56a. Lignes 1–3654 incluses, 3653 jours 2012–21, FNV-1a 64 8bc16902c74ab2e0. t>=4, cible C[t+1]>C[t], égalité classe non-haut, TRAIN 2012–19, MONITOR 2020/21 731 jours. Aucune réserve 2022–26.

I_t=[L_t,H_t]. R(A,B) : 13 classes disjointes d'ordre des extrémités, code supplémentaire P si au moins un intervalle ponctuel (L=H). Ordre conventionnel A avant/meet/overlap/during/starts/finishes/equal et inverses. s=sign(r_t>0) ; v=R(I_t,I_(t-1)); u=R(I_(t-1),I_(t-2)); w=R(I_t,I_(t-2)). 6 bras à support commun :
1 BASE signes des deux derniers rendements.
2 LETTER (s,v).
3 PAIR (s,u,v), ordre temporel.
4 BAG (s,tri(u,v)), témoin sans ordre.
5 TRIANGLE (s,u,v,w), fermeture directe.
6 LAG (s,u,v,R(I_(t-1),I_(t-3))), contrôle fermeture retardée.
Décodeur fréquence Laplace TRAIN, p=(k+1)/(n+2), repli si n<20 vers LETTER (PAIR/TRIANGLE/LAG d'abord PAIR pour TRIANGLE/LAG, puis LETTER), BAG vers LETTER, LETTER/BASE vers prior TRAIN ; classe 1 si p>prior. Fixe avant fit ; pas de retuning. Mesurer BA, accuracy, logloss, annuelles, replis, nombre de triplets distincts (agrégat TRAIN), fraction de paires (u,v) associée à plusieurs w observés dans TRAIN et MONITOR (ambiguïté empirique, pas théorème). Changements/réparations/dégradations et bootstrap apparié circulaire 1000 blocs 30 jours, xorshift32 graine 20261227, borne 5% vs BASE, TRIANGLE/LAG aussi vs PAIR. Fixtures exhaustives intervalles entiers sur 0…4 : exactement une classe pour chaque paire non ponctuelle, miroir, translation/échelle monotone, futur invariance. Deux exécutions identiques, pas de publication de données/poids par cas. Comparaison numérique TWIN historique descriptive, pas de comparaison appariée, jamais de promotion sur cette cohorte.
