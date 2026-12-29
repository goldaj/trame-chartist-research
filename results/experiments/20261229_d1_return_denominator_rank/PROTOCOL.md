# Préenregistrement — rang de rendement : dénominateur asymétrique ou symétrique

Hypothèse distincte de la sélection par volume et des rangs des huit signes : le calcul de l'amplitude peut favoriser mécaniquement les hausses ou les baisses, selon le dénominateur. Un changement de classement pourrait apporter une correction causale au prochain signe, mais une différence de code n'est pas une amélioration.

- Données : BTC/USD Bitstamp D1 épinglé, lignes 1–3654 seulement, FNV 8bc16902c74ab2e0. Réserve 2022–26 fermée.
- Origine : dernière clôture UTC connue, huit rendements clôturés, cible C(t+1)>C(t). Pas d'abstention. Même soutien que l'étude calendrier (warmup 32).
- Trois rangs des amplitudes : A=|C-P|/P, S=|C-P|/(C+P), L=|C-P|/min(C,P). S et L sont strictement monotones l'un de l'autre, donc doivent produire les mêmes ordres avec égalités départagées par récence. Calcul exact par produits croisés.
- Bras : LAST, COUNT8 ; A-MAX, S-MAX, L-MAX (signe du plus grand mouvement) ; A-VOTE, S-VOTE, L-VOTE (somme des poids des rangs positifs strictement supérieure à 18) ; JOINT-MAX (LAST + deux signes maximaux), JOINT-VOTE (LAST + deux votes). Alphabets finis 2/18/4/8 ; ajustement class-conditionnel lissé masse 4 sur TRAIN seulement et score de direction >.5.
- Six fenêtres 2015–2019 puis 2020/21, entraînement expansif antérieur au 1er janvier de l'année précédente (une année d'embargo). Bootstrap circulaire apparié 30 jours, 1000 tirages, graine 20261229+année, borne unilatérale .05. Comparaisons vs LAST, COUNT8 et bras A correspondants, nombres de modifications/réparations/torts.
- Fixtures exhaustives : 5 prix positifs sur quatre observations (625 cas), comparaison S/L, ordre stable, cas d'égalité, préfixes déterministes. Deux exécutions identiques, budget 60 s, 60 évaluations. Pas de changement après les scores ; promotion uniquement sur lot intact indépendant, borne >=60 %, non disponible ici. CUT/TWIN gelés descriptifs, vecteurs exacts non présents.
