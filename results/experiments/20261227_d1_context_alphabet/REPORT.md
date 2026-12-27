# Résultats — alphabet conditionnel et suffixe à durée dynamique, J+1

27 décembre 2026. **Pilote exploratoire de marché, non confirmatoire.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/5f65b05b43895dd87302c8b28685f18446883a26/results/experiments/20261227_d1_context_alphabet/PROTOCOL.md) ; [runner](run.mjs) ; [métriques agrégées](metrics.json). Deux exécutions identiques en JavaScript V8 dans le runtime hébergé du Dot, sans Codex, GPU ou Actions. Le runner Node fourni est la même fonction avec lecture de fichier et sortie JSON ; le wrapper Node n'a pas été exécuté dans ce runtime.

## Source et intégrité

Blob de référence Git a8f2da91cb00fce75117ba5bf000384f240abd56 au commit 17f987a290a2470940c07cc83e5f6fa05072f56a. Huit lectures limitées aux lignes 1–3654 incluses. Date des données du 1 janvier 2012 au 31 décembre 2021, 3653 bougies quotidiennes. Entrée concaténée avec LF final, empreinte FNV-1a 64 8bc16902c74ab2e0 (contrôle reproductible non cryptographique ; blob Git épinglé). Empreinte de la cohorte date:label 54bc126524a967b3. 2913 TRAIN, 731 MONITOR ; 333 non-hausses et 398 hausses en MONITOR ; égalités TRAIN 26, MONITOR 0. Les prix/tokens/poids/prédictions par cas ne sont pas publiés. Bornes, dates, fixtures de causalité, repli et symboles : PASS. Aucun accès à 2022–26.

## Matrice complète

Balanced accuracy en %, delta et borne basse unilatérale descriptive en points face au FIXE de même durée (bootstrap circulaire 1000 × blocs 30 jours). Accuracy et logloss plus annualisation dans JSON. Pas de correction de multiplicité ni choix a posteriori d'un modèle à promouvoir.

| Durée | Alphabet | BA | 2020 | 2021 | Δ FIXE | Borne basse | Répare | Dégrade | Replis |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | FIXE | 48.175 | 43.736 | 52.338 | 0.000 | 0.000 | 0 | 0 | 0 |
| 1 | GLOBAL | 49.873 | 50.622 | 49.549 | 1.698 | -2.180 | 141 | 139 | 0 |
| 1 | CONTEXT | 50.277 | 48.790 | 51.763 | 2.102 | -0.519 | 90 | 84 | 0 |
| 1 | DECALÉ | 50.458 | 46.989 | 53.903 | 2.283 | -0.094 | 91 | 82 | 0 |
| 3 | FIXE | 50.739 | 49.136 | 52.977 | 0.000 | 0.000 | 0 | 0 | 0 |
| 3 | GLOBAL | 47.678 | 47.504 | 47.669 | -3.061 | -5.975 | 107 | 122 | 0 |
| 3 | CONTEXT | 52.375 | 52.576 | 52.218 | 1.636 | -1.434 | 126 | 104 | 0 |
| 3 | DECALÉ | 48.905 | 47.112 | 50.102 | -1.835 | -4.468 | 96 | 127 | 0 |
| 8 | FIXE | 48.482 | 44.836 | 52.443 | 0.000 | 0.000 | 0 | 0 | 0 |
| 8 | GLOBAL | 51.515 | 50.845 | 52.254 | 3.033 | -0.273 | 122 | 92 | 0 |
| 8 | CONTEXT | 50.329 | 50.493 | 50.146 | 1.847 | -1.459 | 130 | 111 | 0 |
| 8 | DECALÉ | 49.897 | 46.873 | 52.654 | 1.416 | -0.355 | 58 | 52 | 0 |
| switch | FIXE | 47.532 | 42.119 | 52.754 | 0.000 | 0.000 | 0 | 0 | 0 |
| switch | GLOBAL | 47.615 | 45.148 | 50.086 | 0.084 | -2.472 | 118 | 139 | 0 |
| switch | CONTEXT | 50.412 | 48.591 | 52.912 | 2.881 | 0.347 | 85 | 73 | 0 |
| switch | DECALÉ | 47.266 | 41.807 | 52.585 | -0.266 | -2.671 | 80 | 95 | 0 |

Prior TRAIN : 50.000 % BA ; persistance : 42.638 %. Référence historique TWIN 56,317 % sur 731 jours : comparaison descriptive uniquement, pas de vecteur apparié ni d'identité prouvée du label ; aucune affirmation de gain contre TWIN.

## Conclusion

- Meilleur score descriptif de la matrice : CONTEXT d=3, 52.375 %, toujours nettement sous la référence historique. Pas d'atteinte de 60 %.
- CONTEXT avec durée dynamique : 50.412 % contre 47.532 % FIXE ; +2,881 points, borne basse +0,347 pt ; 85 réparations et 73 dégradations. Le contrôle DECALÉ de la même durée fait 47,266 %. Ce contraste est par rapport à un témoin faible, sélection multiple et période déjà réutilisée. Il ne justifie aucune promotion. Le CONTEXT d=1 est battu par son contrôle DECALÉ, et d=3 ne bat pas son FIXE de manière établie.
- La grammaire dynamique utilise des suffixes de durées différentes qui ne transportent pas strictement la même information : disponible aux mêmes dates, mais agrégée différemment. Tous les bras ont 12 cellules et même décodeur ; l'optimisation contextuelle cherche davantage de partitions. Le placebo égalise le budget de la recherche des seuils, non toutes les autres différences.
- La multiplication des seuils seule ne suffit pas. Ne pas réoptimiser les 16 bras sur 2020/21. La prochaine hypothèse doit changer le mécanisme de représentation (par exemple relations range/volume à provenance identique, avec contenu continu comme témoin) ou la cohorte admissible. Maintenir les cinq pistes. Aucun ordre ni extrapolation de rentabilité.

## Reproduction bornée

Après extraction **exclusivement** des lignes 1–3654 du blob indiqué, avec LF final : `node run.mjs pre2022.csv`. Les contrôles refusent tout CSV non borné. Les sorties agrégées doivent être identiques (écarts flottants de dernière décimale possibles selon runtime). Les dates cibles sont le jour de la clôture suivante ; les données et le modèle restent séparés de la réserve.
