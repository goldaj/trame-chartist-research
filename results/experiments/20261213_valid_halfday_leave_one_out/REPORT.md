# VALID — le résultat négatif ne vient pas du calcul des résidus réutilisés

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Essai D1 d’origine](../20261213_d1_joint_halfday_residuals/REPORT.md)

**1 826 jours**, même seuil et mêmes régressions. Retirer analytiquement chaque observation TRAIN de sa propre prévision résiduelle change **une décision** du modèle joint, **une** du témoin indépendant et **cinq** de l'incrément ajouté à TWIN. Les quatre scores originaux sont tous reproduits exactement.

| Précision équilibrée | Résidus ordinaires | Résidus hors ligne ajustante |
|---|---:|---:|
| Joint | 48,868 % | 48,928 % |
| Marges indépendantes | 49,012 % | 49,072 % |
| Incrément de couplage + TWIN | 53,944 % | 53,995 % |
| TWIN | 54,521 % | 54,521 % |

Le levier individuel maximum vaut **1,148 %** (moyennes 0,224–0,409 %). L’effet incrémental corrigé reste sous TWIN de **0,525 point**, intervalle par mois **[−1,260 ; +0,209]**. Le contrôle retire une ligne TRAIN à normalisation et pénalité matricielle figées ; il ne constitue pas un nouveau test chronologique d'entraînement et n'utilise aucun label MONITOR pour calibrer les résidus. Identité vérifiée par réajustements explicites sur fixture. Aucun réglage supplémentaire ou accès réserve.