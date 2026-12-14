# D1 · Apprendre les deux demi-journées améliore le modèle direct, pas TWIN
Protocole préalable d7559ce83195670f16b9126956f0c4cffd4d44e5. **Zéro discordance** entre les signes totaux reconstruits et le benchmark. Trois fixtures UTC minuit passent ; 726 jours TRAIN avant 2019, 1 095 MONITOR 2019–21. Toutes les caractéristiques se terminent au plus tard une heure avant l’origine ; les signes des deux demi-journées futures servent uniquement de labels d’apprentissage. 528/1 095 journées ont deux signes opposés. Les six états observables sont traités conjointement, puis la probabilité de hausse est obtenue par somme ; aucune réponse de demi-journée ne sélectionne une règle au moment de prévoir.

| Décodeur | BA | Brier | Réparations / dégradations |
|---|---:|---:|---:|
| TWIN gelé | 55,062 % | 0,247472 | — |
| Binaire direct, mêmes champs | 50,869 % | 0,249626 | 228 / 249 |
| Trajectoire marginalisée | 52,436 % | 0,249367 | 232 / 236 |

Le modèle de trajectoire change 47 décisions face au binaire et gagne **1,567 pp** sur lui, intervalle mensuel 5–95 [+0,770 ; +2,439] pp sur ce lot. Face à TWIN, delta [−5,678 ; +0,465] pp ; pas d’amélioration. L'architecture mérite un contrôle avec une référence mieux préservée avant de la généraliser ; ce n’est ni un objectif atteint ni un lot indépendant de toutes les explorations. Réserve fermée et aucune publication d'étiquettes/prédictions unitaires.
