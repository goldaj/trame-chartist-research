# H1-761 · JOLTSRELEASE — premier test BTC des révisions de l'emploi

55 annonces ordinaires de 2017–21 ; 20 annonces pré-2017 pour ajuster les deux coefficients par bras. Une seule heure admissible par annonce et version. L'heure de diffusion nominale est la source de l'alignement, pas une preuve de réception effective.

| Sur les mêmes 55 heures | Exactitude équilibrée | Corrections / dégradations vs CUT |
|---|---:|---:|
| CUT | 51,008 % | 0 / 0 |
| Révisions de niveau relatif | 52,621 % | 3 / 2 |
| Révisions des taux arrondis | 51,478 % | 1 / 1 |
| Révisions de l'édition précédente | 55,175 % | 4 / 2 |

Écart niveaux−CUT **+1,61 point** sur annonces, IC 95 % par trimestre **[−7,27 ; +10,13] points**, 20 blocs. Le témoin périmé obtient un meilleur score brut ; le test ne permet pas de créditer l'information nouvelle. En testant une heure plus tard (+1 h pour apprentissage et mesure), les trois variantes reproduisent toutes les directions CUT ; le **65,59 %** ponctuel du repère sur ces 55 autres heures ne constitue pas un score global ou une percée. Brier au premier horaire : 0,248290 vs 0,249367 CUT et 0,248008 témoin périmé. Sur les **43 800 origines** avec repli, **55,716 %** pour les niveaux vs **55,714 % CUT**. Permet de tester le corpus, pas de promouvoir une grammaire.

Sources, protocole, empreinte du code et empreinte de la sélection gelée dans `metrics.json`. Vérification du premier horaire strictement postérieur et deux replays identiques sur fichiers d'agrégats et privés. Aucun ordre ni accès à la réserve.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.joltsrelease_h1_761 exotic761/a
python -m research.token_grammar.joltsrelease_h1_761 exotic761/b
cmp exotic761/{a,b}/metrics.json
cmp exotic761/{a,b}/private_predictions.npz
cmp exotic761/{a,b}/selection.json
```
