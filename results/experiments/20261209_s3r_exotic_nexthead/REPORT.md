# H1-887 · NEXTHEAD

**Prédire un peu mieux la lettre n’améliore pas la direction.** Le même réseau voit les dix champs de deux grammaires M1 déjà testées. La cible auxiliaire est la lettre de la fenêtre suivante (fragment ouvert, bascule négative, bascule positive). Elle ne sert qu’à la perte d’apprentissage. Elle n’est jamais donnée au réseau comme entrée.

| Taille × pas | Direction seule | Avec vraie lettre | Avec lettre décalée |
|---|---:|---:|---:|
| 8 × 20 | 55,009 % | 55,128 % | 55,151 % |
| 8 × 80 | 55,421 % | 55,498 % | 55,493 % |
| 32 × 20 | 55,283 % | 55,258 % | 55,205 % |
| 32 × 80 | 55,477 % | 55,466 % | 55,517 % |

TRAIN : 35 044 heures 2013–16 ; MONITOR : mêmes 43 800 origines. Référence CUT 55,714 % ; Ridge avec les mêmes champs 55,647 %. Le contraste principal (32×80, vraie lettre moins direction seule) vaut −0,011 point, IC mensuel 95 % [−0,082 ; +0,060]. Avec vraie lettre, l’écart à CUT est −0,248 point [−0,473 ; −0,032] et le Brier monte de 0,245642 à 0,245749. Les deux graines seules sont aussi dans les métriques. Passer de 20 à 80 pas améliore les scores neuronaux de ce lot préspécifié, sans battre CUT ni la Ridge ; un entraînement plus long à d’autres budgets reste une autre hypothèse.

Sur la **lettre**, le modèle 32×80 atteint 34,85 % de rappel équilibré contre 33,33 % pour la fréquence et le témoin par transitions (log-loss 1,155 vs 1,174 pour les transitions). Le modèle 32×20 donne 35,57 % et 1,115, mais ne prédit pas mieux la direction. La transition naît exclusivement des paires TRAIN. Le contrôle de lettre décalée conserve la fréquence TRAIN et ne constitue pas un nouveau mécanisme de grammaire.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/nexthead_h1_887.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques à l’octet ; temps CPU utilisateur + système 28,1 s puis 27,5 s environ, chargement des données compris, CPU mono-thread. Les prédictions restent privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/nexthead_h1_887.py /tmp/trame-nexthead
```
