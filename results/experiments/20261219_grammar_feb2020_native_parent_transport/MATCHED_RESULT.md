# À seuil identique, la reconstruction réduit les ambiguïtés de 61 % sur le second lot

[Protocole de rejeu](MATCHED_THRESHOLD.md). Les trois réponses API ont été récupérées avec exactement les mêmes empreintes que le [premier calcul de février](REPORT.md). Dans le [code](check.py), seuls `1.001→1.002` et `0.999→0.998` changent. Deux exécutions identiques.

| Lot à ±20 pb | Masques | Sans parent | Avec parent exact | Ambiguïtés levées |
|---|---:|---:|---:|---:|
| Octobre 2018, [test d’origine](../20261219_grammar_native_parent_mask/REPORT.md) | 7 200 | 3 727 | 189 | 3 538 (94,93 %) |
| 3 février 2020, rejeu | 1 440 | 170 | 66 | 104 (61,18 %) |

Sur février : zéro issue vraie éliminée ou singleton faux avec le bon parent. Le parent précédent rejette 600 des 1 380 masques appariables ; aucun singleton entièrement faux dans ce lot. Minute zéro : 11/24 encore ambiguës avec l’ouverture fiable, contre 24/24 pour la règle conservatrice sans ouverture attestée.

L’effet existe dans les deux lots mais son ampleur varie à seuil égal. Le résultat de 19,0 % à ±10 pb ne remplace ni le 61,18 % ci-dessus ni les 94,93 % historiques. Ni masque indépendant ni fréquence d’erreur réelle ; cet audit ne mesure pas de prévision. Réserve fermée.