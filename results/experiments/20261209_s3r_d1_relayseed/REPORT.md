# D1-680 · RELAYSEED — les exemples hors pli J+1 sont prêts

**1 430 jours** strictement antérieurs à 2017, 47 plis mensuels, dernier jour 31 décembre 2016, min. 375 observations ajustées par pli et **21 jours** minimum entre la dernière cible de TRAIN et la première du mois. Les deux grammaires observent les mêmes 17 clôtures H1, la dernière deux heures avant l'origine. Pas de candidats sur 2017–21 à ce stade.

**558 désaccords** (39,02 %) : effacement multi-échelle correct sur 274 (49,10 %), rang sur 284. 125 à 154 désaccords par année à disposition d'un futur test. BA interne : 50,466 % pour effacement, 51,034 % pour rangs, 50,433 % pour la moyenne. Les décodeurs sont appris sans TWIN ; ce ne sont ni les scores de D1-666 ni une validation indépendante, et les 558 désaccords ne sont pas indépendants dans le temps.

Un futur relais peut tester un mécanisme frugal sur les cas où les deux bras divergent, face au choix constant et à la moyenne, sans apprendre sur MONITOR ni conditionner le score global à l'abstention. La sélection du mécanisme devra rester fixe et s'accompagner d'un témoin de fréquence de bascule.

Fixture de non-rétroaction et deux replays privés/agrégés identiques, 0,590 s CPU au premier. Aucun poids ni résultat par origine publié. Réserve fermée.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.relayseed_d1_680 daily680/a
python -m research.token_grammar.relayseed_d1_680 daily680/b
cmp daily680/{a,b}/metrics.json
cmp daily680/{a,b}/private_predictions.npz
```
