# Masses empiriques d'intervalles d'émission J+1 · transfert H+1

**Pas de transfert confirmé.** Le modèle identifie les événements rares de fermeture de façon beaucoup moins fiable que le taux global de prédiction du type ne le laisse croire. Aucun filtre promu.

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/0548ecd41d016296a75a25db2abbb966e83cbb5c/results/experiments/20261228_d1_empirical_emission_interval_mass/PROTOCOL.md), [code](run.js), [agrégats](metrics.json). Deux exécutions identiques en environ 20,3 s cumulées ; 3 124 fixtures exactes rationnelles. Le CSV est limité aux 3 653 jours 2012–21, sans réserve. 42 évaluations causales et six oracles non causaux.

| DEV | LAST | EMP-DIRECT | EMP-TOP1-EXCL | EMP-EXCL-ONLY | Borne EMP-EXCL-ONLY vs LAST (pp) | Oracle |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 44,059 | 44,059 | 43,892 | -5,077 | 47,083 |
| 2016 | 46,932 | 46,932 | 46,932 | 51,355 | -0,011 | 52,042 |
| 2017 | 46,597 | 46,597 | 46,597 | 45,952 | -3,545 | 51,742 |
| 2018 | 44,368 | 44,368 | 44,368 | 51,062 | 2,518 | 48,785 |
| 2019 | 51,005 | 51,005 | 51,304 | 52,700 | -1,928 | 55,642 |
| 2020–21 | 57,362 | 57,362 | 57,187 | 56,936 | -3,617 | 61,250 |

Sur 2020–21, le type E top1 est exact 638/731 (87,278 %), mais la règle exclusive n'agit que 4 fois et trouve le bon E 1 fois. À l'inverse, forcer le meilleur event exclusif élargit à 393/731 origines ; 69/79 vrais événements exclusifs correctement détectés (rappel 87,342 %, précision 17,557 %). Le résultat se dégrade de -3 réponses nettes, borne -3,617 pp. Les échelles retardée et courante ont des décisions agrégées identiques pour TOP1 ; le préfixe retardé échoue à attribuer une masse non nulle à 134 événements vrais, contre aucun avec préfixe courant. La marginale EMP-DIRECT est exactement LAST sur 2557 décisions. L'intervalle exact ne crée pas de signal directionnel.

2018 : EXCL-ONLY gagne localement 24 réponses et borne +2,518 pp contre LAST, mais LAST est alors orienté à l'envers (son inverse vaut 55,632 %). Ce résultat n'établit donc pas une nouvelle information. Ne pas sélectionner ce bras rétrospectivement.

L'oracle atteint 61,250 % en 2020–21, +29 réponses, borne +2,782 pp ; il connaît la vraie classe E suivante, donc il ne s'agit pas d'une prévision. Il confirme le diagnostic de couverture/précision du détecteur, pas une capacité de trading. Prochaine question : information indépendante de la trajectoire de clôture (mèches/volume mesurés à t, et contrôle de décalage), plutôt que retoucher la taille de l'échelle.
