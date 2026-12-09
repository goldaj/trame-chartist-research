# D1-814 · GRAYCHORD

**L’historique M1 ancien offre trop peu de circuits complets pour ajuster le candidat.** Les quatre lettres du corps et des mèches forment un anneau Gray : deux voisins ne diffèrent que par un bit. Le mot attend d’avoir parcouru toutes les arêtes dans un sens sans avoir l’ensemble inverse, puis il ferme au saut diagonal qui retourne les deux bits. Un symbole nul ou non négocié interrompt la phrase sans combler de trou.

| Variante | Jours d’émission 2017–21 | Fermetures TRAIN 2015–16 / 2013–16 | Précision avec TRAIN long |
|---|---:|---:|---:|
| M1, circuit puis diagonale | 716 | 5 / 12 | pas de fit |
| M5, même définition | 384 | 21 / 46 | 53,589 % |
| M1, arêtes couvertes dans n’importe quel sens puis diagonale | 728 | 5 / 12 | pas de fit |
| M1, circuit complet sans attendre la diagonale | 1 011 | 26 / 51 | 53,469 % |
| TWIN gelé | repli, 1 826 jours | — | 54,521 % |

Le candidat M1 ferme 39,2 % des jours d’évaluation contre 0,83 % en TRAIN long. Il réplique donc TWIN **par repli**, pas parce que la grammaire a obtenu 54,521 %. L’agrégation M5 est moins fréquente à l’évaluation, mais franchit le minimum d’apprentissage ; 153 décisions changent, Brier 0,249385 (TWIN 0,247736). Sur 170 jours de fermeture M1+M5, le modèle M5 fait 50,652 %, contre 52,369 % pour la référence. Tester au préalable la stabilité temporelle d’un motif reste nécessaire même s’il est abondant dans le jeu d’évaluation.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/graychord_d1_814.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures de circuit, de diagonale et de non-réécriture. Données individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/graychord_d1_814.py /tmp/trame-graychord
```
