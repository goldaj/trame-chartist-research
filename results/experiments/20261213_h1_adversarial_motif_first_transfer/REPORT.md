# H1 · Le motif robuste à un retournement ne bat pas le repère

**8 687** origines admissibles en 2021 (99,17 % des 8 760 cibles) ; 8 358 origines TRAIN 2020. Les 73 hors support conservent CUT.

| Variante | Sur les mêmes 8 687 | Avec repli CUT sur les 8 760 | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| CUT local | **53,741 %** | **53,807 %** | 0 / 0 |
| Part haussière + part active | 53,609 % | 53,677 % | 235 / 243 |
| Motifs naïfs | 53,413 % | 53,483 % | 262 / 287 |
| Motifs robustes | 53,582 % | 53,651 % | 249 / 259 |
| Motifs robustes, signes lus à l’envers | 53,631 % | 53,699 % | 238 / 244 |

Le motif robuste fait mieux que le motif naïf mais pas que les proportions seules ni le témoin d’ordre inversé. Écart apparié vs CUT : **−0,158 point**, intervalle exploratoire rééchantillonné par semaine **[−0,573 ; +0,236]**. Le résultat est concordant avec le premier pilote J+1, sans constituer une confirmation indépendante. Aucun signal, seuil, poids ni prix par cas exporté ; aucune réserve ouverte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).