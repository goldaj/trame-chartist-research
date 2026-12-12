# VALID : le contraste volume–mouvement ne gagne pas après contrôle de la masse plate

Sur 35 040 heures (35 039 admissibles), 1 898 présentent du volume dans au moins une sous-bougie à retour nul. La permutation globale change leur part de volume sur 1 947 heures (elle peut en créer comme en retirer). La permutation conditionnelle garde cette part exactement et change le contraste sur 35 031 heures (99,98 %). C'est donc un témoin effectif du couplage, même lorsque le volume plat est fixe.

| Variante | BA | Corrections / dégradations vs CUT |
|---|---:|---:|
| CUT | 56,282 % | — |
| Résidu original | 56,240 % | 88/103 |
| Volume plat seul | 56,265 % | 53/60 |
| Contraste seul | 56,248 % | 85/97 |
| Contraste + plat | 56,230 % | 93/112 |
| Contraste permuté conditionnellement + plat | 56,254 % | 161/172 |

Le contraste + plat et son témoin diffèrent dans 400 décisions, mais aucun gain (IC du delta [−0,134 ; +0,081], point −0,024). Leur standardisation marginale et pénalité rendent leur réécriture non équivalente au résidu brut, comme pour le [contrôle macro de base](../20261212_h1_rate_basis_invariance/REPORT.md). Le meilleur score d'un témoin n'est pas un signal à promouvoir. Aucun accès réserve. L'original et le témoin global reproduisent les résultats parents.

Rejouer depuis le bac avec `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` ; [lecteur parent](../20261212_h1_signed_impact_residue/check.py) renommé `impact_input.py`, conserver les autres dépendances du rapport parent. Identités et préservation de la masse testées dans le code.
