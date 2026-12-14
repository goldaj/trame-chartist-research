# VALID · Actualiser les erreurs récentes ne suffit pas à choisir le bon algo

Protocole préalable 0200b0ac67c21b98b0a0a52f8b9fb1ce320fab38. Menus 235/209, TRAIN 2017–18, MONITOR 2019–21. Terciles et poids de classe fixés en TRAIN. Aux instants monitor, l’actualisation ne lit que les réponses closes strictement avant l’origine courante, vérifié ligne par ligne. L'algorithme est libre de changer à toute origine avec désaccord ; aucun délai entre deux changements.

| Bras | H+1, 26 279 heures | J+1, 1 095 jours | Réparations / erreurs ajoutées J+1 |
|---|---:|---:|---:|
| CUT / TWIN | 55,964 % | 55,062 % | — |
| Règle gelée | 55,964 % | 55,062 % | 0 / 0 |
| Mise à jour avec demi-vie de 90 jours, par tercile | 55,964 % | 54,307 % | 9 / 18 |
| Même mise à jour sans distinguer le tercile | 55,964 % | 54,806 % | 1 / 4 |

Sur l’heure, aucun état n’atteint le seuil fixé de 55 % sur ce protocole ; l’évaluation est donc un repli exact, pas une absence de désaccords. Au jour, détailler le volume de votes plus récents fait empirer les choix : quantiles 5–95 % mensuels de la différence [−1,489 ; −0,040] point avec terciles et [−0,593 ; 0] sans. Une mémoire récente des erreurs est causalement possible mais cet état ne distingue pas les réparations. Aucun score confirmé, réserve fermée.
