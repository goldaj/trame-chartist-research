# H+1 — deux sous-cibles M30 vérifiées sur les 25 391 origines anciennes

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [CUT hors plis ancien](../20261213_h1_cut_pre2017_oof/REPORT.md)

**25 391/25 391** lignes ont le support M1 continu exigé et les deux extrémités vérifient exactement les clôtures source H1. On a donc une décomposition de la cible horaire à la minute près sans autre population sélectionnée ; les timestamps du fichier correspondent au **début** des bougies. Le milieu et la fin sont des labels, jamais des entrées au moment de la prévision.

- **13 772/25 391 (54,24 %)** ont deux mouvements M30 strictement opposés. Les parts annuelles sont 54,49 %, 53,86 % et 54,38 %.
- Le premier mouvement s'oppose au mouvement horaire dans **6 427** cas ; le second dans **7 128**. Parmi les deux moitiés opposées, **217** se compensent exactement sur l’heure.
- Au moins une moitié est plate dans **1 018** cas. Ne pas traiter plat comme synonyme de baisse dans une tête auxiliaire à trois états.

Un vote des deux seuls signes serait indéterminé sur plus de la moitié de ces heures. Un futur essai doit apprendre les amplitudes conjointes (ou une supervision souple de leur somme), comparer à une tête directe et publier la classe horaire native. La décomposition elle-même ne prédit rien. Deux relectures exactes ; vérification d’empreintes des entrées ; aucun calcul sur des bougies à partir de 2017, aucune réserve.