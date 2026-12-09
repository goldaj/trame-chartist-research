# H1-764 · RELAYSEED — les exemples hors pli pour le relais sont prêts

**42 408 heures strictement antérieures à 2017**, du 1er mars 2012 au 31 décembre 2016 à 23 h UTC, 58 plis mensuels et 21 h minimum entre dernière cible ajustée et première cible notée. Plus petit second demi-TRAIN : 689 heures. La reconstruction des corps ne voit ni sa propre cible directionnelle ni le demi-TRAIN du décodeur ; les deux décodeurs voient les mêmes origines et la même dernière clôture t−2. Les plis ou fenêtres peuvent cependant se chevaucher entre dates voisines : les heures ne sont pas indépendantes.

- **19 752 désaccords** (46,58 %). Innovation correcte dans 9 846 (49,85 %), rangs dans 9 906. Aucun bras n'est un vainqueur clair sur les désaccords internes.
- BA interne : 50,495 % innovation, 50,585 % rangs, 50,698 % moyenne. Ces variantes ajustées sans CUT, sans information de t−1 et sur budgets mensuels limités ne sont ni H1-752 ni CUT, et le lot ne confirme aucun score extérieur. Une future comparaison à CUT doit le dire.
- Suite prévisible : définir un problème **avantage relatif sur le désaccord**, sur variables passées et faible nombre de classes, avec références rangs seul, innovation seule, moyenne et choix constant. Figer les règles avant toute lecture de la mesure. Aucun sélecteur ni résultat 2017–21 dans cette étape.

Validation des origines, fixture avec changement futur et deux replays privés/agrégés identiques. Une tentative a été arrêtée par la garde d'inclusion d'une clôture pile à la frontière ; la version finale refuse la bougie avant de lire ses cellules d'OHLC. Les résultats conservés n'incluent aucune cible au 1er janvier 2017. Aucun accès à la réserve 2022–26, aucune prédiction par origine publiée.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.relayseed_h1_764 exotic764/a
python -m research.token_grammar.relayseed_h1_764 exotic764/b
cmp exotic764/{a,b}/metrics.json
cmp exotic764/{a,b}/private_predictions.npz
```
