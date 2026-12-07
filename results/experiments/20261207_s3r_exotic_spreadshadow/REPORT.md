# H1-219 SPREADSHADOW

Sur 43 800 origines BTC horaires (2017–21), retirer le mouvement ETH/BTC expliqué par BTC/USD donne **55,684 %**, sous CUT (**55,714 %**). ETH/BTC brut à 55,675 %, pente retardée à 55,677 %. Δ vs CUT −0,030 point, IC95 % apparié mensuel [−0,108 ; +0,042] ; borne unilatérale corrigée −0,114 point. 12 mois gagnants sur 22 ajustables face à CUT, 317 décisions changées (0,73 % de la masse équilibrée), trop peu même en les corrigeant toutes pour atteindre le seuil de 60 % sur la cohorte. Brier 0,245651 contre 0,245642 ; aucun apport établi.

Parmi 16 955 origines compatibles avec l'historique exact et la marge d'une heure, 15 627 sont ajustables ; sur elles la direction vaut 55,13 % contre 55,22 % pour CUT. Ce n'est pas un test de cotation ETH/USD sur une place commune ; le calcul compare des rendements issus de deux marchés distincts et peut capturer le dénominateur commun, pas un effet causal. Réemploi des 24 mois d'archives Binance ETH/BTC épinglés par H1-190, aucun téléchargement. Fixtures : résidu connu, échelle, édition future, trou horaire, isolation des labels de calibration. Deux exécutions, métriques et archive privée identiques.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_219_SPREADSHADOW.md) · [Code](/research/s3r_exotic/spreadshadow_h1_219.py) · [Métriques](metrics.json). Réserves 2022–26 intactes ; résultat exploratoire sans trading.

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.spreadshadow_h1_219 --private ethphase_sources --out exotic219
```
