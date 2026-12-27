# Détection causale des inversions de la transition signe/signe — J+1

**Verdict : pas d'amélioration robuste.** La fenêtre exploratoire 2020/21 atteint 57,362 % avec une règle fixe qui apprend à inverser la direction précédente. EWMA reproduit exactement cette orientation. Le détecteur bayésien BOCPD fait 56,017 % : −1,345 point, borne descriptive −4,063. Il change 64 fois d'orientation, contre zéro pour le témoin. En 2015 et 2017, EWMA améliore le témoin fixe mais le retard de 30 jours donne aussi une amélioration ; les fenêtres 2016, 2018 et 2019 ne confirment pas EWMA. BOCPD ne donne aucune borne positive face à FIXED sur les six fenêtres. 

| Fenêtre | TRAIN | Test | PERSIST | FIXED | EWMA | BOCPD | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1094 | 365 | 44.059 % | 44.059 % | 55.941 % | 52.568 % | 56.424 % |
| 2016 | 1459 | 366 | 46.932 % | 53.068 % | 50.806 % | 49.515 % | 50.339 % |
| 2017 | 1825 | 365 | 53.403 % | 46.597 % | 52.880 % | 49.931 % | 53.187 % |
| 2018 | 2190 | 365 | 44.368 % | 55.632 % | 51.795 % | 47.636 % | 51.526 % |
| 2019 | 2555 | 365 | 48.995 % | 51.005 % | 49.974 % | 51.455 % | 51.022 % |
| 2020–21 | 2920 | 731 | 42.638 % | 57.362 % | 57.362 % | 56.017 % | 55.692 % |

**Interprétation.** L'oracle de choix entre un signe et son opposé atteint 100 % par construction, indépendamment de la présence d'un signal. C'est un contrôle du code, pas un progrès scientifique en prédiction. Le problème est l'identification causale de l'orientation future. Même un détecteur de changements rapide, mis à jour avec la vraie réponse après chaque clôture, peut confondre fluctuations d'échantillonnage et changements de mécanisme. Les gains isolés contre un témoin fixe faible ne justifient pas de choisir une variante. Pas de preuve qu'une inversion soit exploitable hors historique.

Protocole avant exécution : 0951ac22bf82d17b764654157467e48f51b0c8d3. 6 règles × 6 fenêtres = 36 bras/replays dépendants, dont six oracles non causaux. Deux exécutions identiques, 9,1 s cumulées V8, contrôles d'intégrité et de préfixes PASS. Le fichier metrics.json contient les agrégats, réparations, dégradations, basculements et bornes par blocs. Reproduction : node runner.js <CSV limité strictement aux lignes 1–3654 de la source épinglée, LF final>. Ne pas lire la réserve. TWIN 56,317 % reste le repère historique non apparié. Aucun objectif 60 % confirmé, aucune promotion, aucun conseil financier. Poursuivre les sources indépendantes plutôt que multiplier hazards ou demi-vies sur ce même lot.
