# H1-435 · JOINTLETTER : la prochaine lettre s’améliore sans améliorer la hausse

La lettre suivante décrit conjointement prix et volume, et ses quatre classes positives indiquent exactement l’étiquette hausse de la cohorte. La distribution est prédite avant que l’heure cible ne soit close ; additionner ces quatre probabilités produit une estimation de hausse, utilisée ici pour corriger CUT par rapport à la fréquence de hausse des lettres en apprentissage.

| Bras | Lettre exacte (43 056) | Perte bits/lettre ↓ | Direction H+1 équilibrée (43 800) | Brier direction ↓ |
|---|---:|---:|---:|---:|
| Unigramme / CUT sans correction | 16,53 % | 2,969 | 55,714 % | 0,245642 |
| Suffixe prix seul | 18,58 % | 2,938 | 55,405 % | 0,246179 |
| Suffixe prix-volume retardé | 15,77 % | 2,990 | 55,658 % | 0,245881 |
| Suffixe récent prix-volume | 20,18 % | 2,908 | 55,259 % | 0,246344 |

Le vrai contexte progresse de **3,65 points** sur la lettre, mais perd **0,455 point** face à CUT sur la direction (IC descriptif [−0,711 ; −0,204]). Même face au suffixe prix seul, le volume aide la lettre conjointe mais pas la direction dans ce test. Le score conjoint peut récompenser une meilleure estimation du volume ou de l'amplitude sans que la masse totale des classes « hausse » progresse ; l’étude ne quantifie pas le partage du gain entre ces composantes. Voir aussi [D1-350](../20261207_s3r_d1_lettergap/REPORT.md), où les cibles symboliques sont intrajournalières, non directement la cible J+1.

[Code](../../../research/token_grammar/jointletter_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures : pas de recodage de l’alphabet par une modification future, ni d’utilisation des labels d’évaluation par le décodeur ; égalité exacte de l’étiquette hausse ; deux relectures identiques. Réserve fermée.