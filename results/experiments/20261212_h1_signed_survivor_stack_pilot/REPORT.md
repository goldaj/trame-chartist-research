# H+1 : suivre la bougie qui efface deux témoins dégrade CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Automate figé](../20261212_gram_signed_survivor_stack/REPORT.md). Référence CUT, 43 800 origines, 61 blocs de mois d'origine. Les cibles sont vérifiées sur les clôtures Bitstamp. Aucune réserve ni valeur individuelle publiée.

| Bras | Précision équilibrée | Brier | Émissions | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| CUT | **55,714 %** | **0,245642** | 0 | – |
| Deux piles signées et fraîches | 54,209 % | 0,248378 | 5 678 | 2 262 / 2 917 |
| Signal retardé d’une heure | 54,507 % | 0,247510 | 5 678 | 1 565 / 2 090 |
| Corps frais sur la grille retardée | 54,643 % | 0,247550 | 5 627 | 1 824 / 2 289 |
| Pile commune | 53,177 % | 0,250094 | 7 719 | 3 063 / 4 173 |

**−1,505 point** pour le candidat, intervalle apparié **[−1,829 ; −1,168]**. Avec le même nombre de fermetures, le témoin retardé est moins mauvais. Bien que l'oracle des 5 678 heures d'émission pourrait atteindre **61,382 %** en corrigeant toutes les erreurs pour cette grille, la règle réelle est très loin de ce plafond. Aucune promotion ni inversion rétrospective du signe sur ce lot. Résultat auxiliaire hors compteur.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_signed_survivor_stack_pilot/check.py results/experiments/20261212_gram_signed_survivor_stack/check.py`.