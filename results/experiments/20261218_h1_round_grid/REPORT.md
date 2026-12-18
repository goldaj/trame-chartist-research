# BTC H+1 : les niveaux ronds en dollars ne battent pas leurs témoins

L'ajout de la proximité aux niveaux ronds a fait **55,228 % contre 55,308 %** pour CUT. Le témoin décalé d'un quart de pas obtient le meilleur score ponctuel, sans amélioration crédible. Le test porte sur 26 277 origines d'entraînement et 17 520 origines de suivi. Les labels de suivi concordent à 100 % avec la variation des clôtures minute attendues.

| Variante | Balanced accuracy | 2020 | 2021 | Réparées / ajoutées face à CUT |
|---|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | 0 / 0 |
| Mouvement seulement | 55,230 % | 56,803 % | 53,679 % | 30 / 43 |
| Niveaux ronds USD | 55,228 % | 56,849 % | 53,631 % | 80 / 93 |
| Décalage d'un quart de pas | 55,325 % | 56,881 % | 53,791 % | 168 / 164 |
| Décalage d'un demi-pas | 55,228 % | 56,893 % | 53,586 % | 94 / 107 |

Écart rond − CUT : −0,080 point, intervalle bootstrap apparié par jour à 95 % [−0,224 ; +0,063]. Contre le mouvement seul, l'écart de la grille réelle est −0,002 point avec 80 corrections et 80 erreurs ajoutées. Le léger avantage ponctuel du quart de pas face à CUT vaut +0,017 point [−0,197 ; +0,235]. Ces bandes, transformations et cohortes ne soutiennent pas un effet distinctif des niveaux ronds. **Aucune promotion ni accès à la réserve 2022–2026.**

Reproduire : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py chemin/trame-recovery chemin/exotic115/private_predictions.npz` (Python 3.12.16 ; NumPy 2.3.5 ; SciPy 1.17.0 ; scikit-learn 1.8.0). Le script vérifie le hash de la banque et les bornes temporelles des cinq fichiers minute 2017–2021. [Protocole](PROTOCOL.md) · [Mesures](metrics.json).
