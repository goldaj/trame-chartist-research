# D1 · Les échos d’une journée à l’autre ne battent pas TWIN

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **1 826 clôtures cible UTC**, sur lesquelles comparer chaque profil horaire achevé à ceux du jour −1, −2 et −7. Leurs similarités médianes à heure inchangée sont −0,0322, −0,0017 et +0,0033. Fixture d’écho et rotation, contrôle de conservation, de continuité, coupure du futur et garde de minuit réussis. L'erreur de nom de fonction au premier essai s'est produite avant fit et a été corrigée, sans modifier la règle.

| Bras | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Écho à heure UTC identique | 52,436 % | 0,248284 | 120 / 157 |
| Modèles déphasés de six heures | 51,504 % | 0,248087 | 156 / 209 |
| Profils triés sans ordre | 51,868 % | 0,248491 | 170 / 215 |

Écho − TWIN **−2,085 points** (IC blocs [−4,128 ; −0,142]). Écho − déphasage +0,932 point [−1,083 ; +3,062]. Le classement descriptif contre le placebo ne confirme pas un signal d'alignement horaire et ne peut pas justifier une promotion. Aucune réserve ni cas individuel publié.
