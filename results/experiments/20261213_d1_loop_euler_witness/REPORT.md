# D1 · Le témoin à transitions identiques ne confirme pas l’intérêt de l’ordre des boucles

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Un chemin réarrangé conserve exactement le premier et le dernier palier et le multiensemble des couples successifs dirigés, répétitions comprises. Sur **1 826 jours**, **1 687 mots** (92,39 %) et **1 004 vecteurs** (54,98 %) changent. Fixture de collision, reproduction de préfixe et contrôle UTC réussis. L’activité est bien préservée par construction, contrairement à [l’ancien témoin](../20261213_valid_loop_erasure_activity_alias/REPORT.md).

| Bras | Précision équilibrée | Brier | Réparations / erreurs ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Ordre réel, boucles | 52,307 % | 0,248202 | 93 / 139 |
| Témoin eulérien, mêmes transitions | 52,596 % | 0,248055 | 99 / 139 |

Réel − témoin : **−0,288 point**, IC95 % par blocs **[−1,266 ; +0,728]**. L'avantage ponctuel du vrai ordre contre l'ancien témoin inversé ne se retrouve pas avec ce nouveau contrôle. Les deux versions restent sous TWIN ; aucune promotion. Une réalisation pseudo-aléatoire fixe par jour, non uniforme sur tous les chemins, ne constitue pas un test universel des dépendances d'ordre supérieur. Pas de réserve ni de cas publiés.
