# BTC H+1 — Le volume ordonné n’aide pas l’aire prix-volume

**55,018 %** sur 17 520 heures pour l’aire construite avec le vrai ordre des volumes. CUT fait **55,308 %** ; l’aire avec un volume uniforme par minute fait **55,119 %**, et les deux témoins qui dérangent l’ordre des volumes font aussi un peu mieux que l’aire réelle. L’information testée ici n’ajoute donc pas de gain directionnel.

| Version | 2020 | 2021 | Total | Corrections / erreurs ajoutées vs CUT |
|---|---:|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | 55,308 % | 0 / 0 |
| Contexte graphique sans aire | 56,616 % | 53,396 % | 54,995 % | 142 / 197 |
| Aire à volumes réels | 56,628 % | 53,430 % | 55,018 % | 143 / 194 |
| Aire à volumes inversés | 56,740 % | 53,451 % | 55,084 % | 133 / 172 |
| Aire à volumes permutés | 56,719 % | 53,464 % | 55,080 % | 133 / 173 |
| Aire à volumes uniformes | 56,752 % | 53,509 % | 55,119 % | 133 / 166 |

**Pourquoi ce token ?** Sur 61 clôtures minute au même décalage prudent que le panel des [extrema](../20261216_trame_h1_persistent_extrema/REPORT.md), faire évoluer ensemble le prix logarithmique normalisé entre ses extrêmes et le volume cumulé normalisé par le total des 60 minutes. L’aire orientée par rapport à l’origine du repère est l’antisymétrie discrète `½ Σ(P_i V_{i+1} − P_{i+1} V_i)` : elle change selon que le volume arrive tôt ou tard par rapport au chemin des prix. Ce n’est ni le volume absolu ni un volume à venir. Les témoins gardent les mêmes prix et mêmes origines ; inversion et permutation fixe (graine 190916) conservent aussi la distribution des volumes minute. Uniforme isole le simple ordre temporel.

Protocole borné avant exécution : un seul signal supplémentaire, même résumé graphique (déplacement normalisé, niveau final, positions des deux extrêmes, amplitude), ridge 0,1 ajusté sur 26 277 origines 2017–2019, coefficient résiduel 0,25 et seuil CUT. Test commun intégral 2020–2021. Pas d’ajustement des témoins, aucune exclusion de cas MONITOR, aucune consultation de la réserve. Les hashes des fichiers minute et des prédictions de référence sont vérifiés par le code. Les contrôles ne prouvent pas que le volume est inutile ; ils invalident la valeur incrémentale de **ce** signal, dans cette configuration.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <racine-des-caches-pre2022>`. Résultats agrégés identiques octet pour octet au rejeu, SHA-256 `56c082ced73962b80beb1e7c484a31ec37ee7db4ef323902dfdecc0d74e9defd`. Aucun prix ou cas individuel publié.
