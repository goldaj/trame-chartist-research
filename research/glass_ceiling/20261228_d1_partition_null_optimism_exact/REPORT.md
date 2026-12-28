# Biais de capacité exact du contexte enrichi J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/058eefae5e9a8e00e629fa2ff20c09d86cde3abd/research/glass_ceiling/20261228_d1_partition_null_optimism_exact/PROTOCOL.md). 24 diagnostics TRAIN seuls, 284 fixtures, 4 096 petites permutations indépendantes, mêmes compteurs que preuve H1. Six max TRAIN LOOKUP reproduits à 1e−12 de [factorisation J+1](../../results/experiments/20261228_d1_factorized_joint_context/REPORT.md). Calcul BigInt des probabilités hypergéométriques et somme de fractions exactes, arrondi décimal uniquement à l'export. 

| TRAIN avant | N | AVRP max BA TRAIN % | Espérance exacte nulle % | Gain observé reproduit en espérance |
|---|---:|---:|---:|---:|
| 2015 | 1062 | 88,988 | 89,385 | 101,074 % |
| 2016 | 1427 | 86,470 | 87,196 | 101,994 % |
| 2017 | 1793 | 84,860 | 85,101 | 100,702 % |
| 2018 | 2158 | 83,075 | 83,035 | 99,880 % |
| 2019 | 2523 | 81,464 | 81,487 | 100,074 % |
| 2020 | 2888 | 80,829 | 80,123 | 97,666 % |

**Avant 2020, LOOKUP à 80,829 % TRAIN a une espérance nulle exacte de 80,123 %, reproduisant 97,666 % du gain contre LAST50,592 %.** Dans quatre fenêtres anciennes, le nul est presque égal ou supérieur au maximum observé. Sur TRAIN récent, 2 497/2 888 observations AVRP sont dans cellules ≤5, auxquelles correspondent 93,478 % du gain attendu sous nul. Comparaison H1 : 98,139 % du gain AVRP expliqué sous même modèle nul, 75,56 % du gain attendu dans cellules≤5. 

| Alphabet TRAIN avant 2020 | États vus | Max BA TRAIN % | Nul exact % | Fraction du gain vs LAST |
|---|---:|---:|---:|---:|
| LAST | 2 | 50,592 | 50,592 | — |
| WORD8 | 256 | 63,290 | 61,728 | 87,698 % |
| WORD8-AV | 914 | 73,253 | 72,367 | 96,090 % |
| WORD8-AVRP | 1488 | 80,829 | 80,123 | 97,666 % |

Même phénomène à deux horizons : le plafond empirique monte en multipliant états peu vus, même sans signal au-delà du dernier signe dans ce modèle nul. Formule et preuve de linéarité d'espérance dans [diagnostic H1](../20261228_partition_null_optimism_exact/REPORT.md). Le nul conserve l'occupation des cellules et compte classe×LAST, mais rompt la cohérence temporelle entre signes passés et labels futurs ; pas p-value, ni estimation du plafond théorique, ni démonstration d'absence de signal. Aucun nouveau fit ou prévision : les résultats DEV négatifs du lot précédent demeurent distincts.

Reproduction : `node run.js <CSV borné lignes 1–3654>`, V8 monothread <0,2 s. Les clés et agrégats sont construits uniquement pour labels avant2020; un premier calcul construisait les clés de 2020/21 en mémoire mais ne les utilisait jamais dans les statistiques. Correction de périmètre et second calcul donnent JSON identique. FNV1a64 8bc16902c74ab2e0, Git SHA a8f2da91cb00fce75117ba5bf000384f240abd56; aucune donnée après2021, aucun nouveau téléchargement ni export de données individuelles. Réserve fermée.
