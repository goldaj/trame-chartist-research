# J+1 — Choisir l’expert sur la précision équilibrée récente ne bat pas le routeur Brier
Les trois experts, leurs prévisions et le seuil TWIN restent identiques. Seule change la règle de choix à chaque jour : score Brier, nombre d’erreurs brut ou moyenne des erreurs par classe sur les 28 dernières réponses closes.

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Sélecteur Brier | **58,133 %** | 55,616 % |
| Sélecteur sur erreurs brutes | 57,297 % | 54,266 % |
| Sélecteur sur erreurs équilibrées | 57,403 % | 53,985 % |

L’alignement explicite sur la métrique finale ne donne pas un meilleur choix : en 2021, −1,71 point face à TWIN (intervalle par mois [−3,66 ; −0,27]) et 4 réparations pour 10 nouvelles erreurs. La différence contre le sélecteur au Brier n’est pas tranchée par les blocs, mais le nouveau sélecteur ne montre aucun gain à retenir. La faible fenêtre peut rendre le classement sur taux d’erreur instable ; ce point reste une interprétation, pas une causalité établie.

Précontrôle UTC, empreintes et mutation de réponse future vérifiés. Rejeu un fil sous verrou D1 : `PYTHONPATH=. python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Routeur Brier](../20261215_d1_prequential_three_expert_loss_switch/REPORT.md). Réserve fermée.
