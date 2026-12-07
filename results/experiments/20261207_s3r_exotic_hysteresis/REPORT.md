# H1-217 HYSTERESIS

Sur 43 800 origines BTC horaires (2017–21), retenir le dernier choc hors seuil donne **55,606 %**, sous CUT (**55,714 %**). L'ordre inversé sauf dernier choc donne 55,584 %, le simple bilan des franchissements 55,619 %. Δ vs CUT −0,108 point, IC95 % apparié mensuel [−0,228 ; +0,022] ; borne unilatérale corrigée −0,244 point. 19 mois gagnants sur 59 ajustables et 728 décisions changées (1,66 % de la masse équilibrée), insuffisant même avec des corrections parfaites parmi ces décisions pour les 60 %. Brier 0,245672 contre 0,245642 ; le témoin inversé a le Brier brut le plus bas (0,245567).

Le relais permet de distinguer deux séquences de chocs identiques en amplitude et fréquence mais d'ordre opposé ; la fixture le vérifie. Il n'améliore pas ici la prévision et la fenêtre réinitialisée ne teste pas une mémoire persistante au-delà de 16 heures. Les témoins utilisent les mêmes rendements et la même capacité. Toutes les origines avaient les 17 clôtures requises ; le premier mois reste à CUT faute de calibration antérieure sur cette archive. Fixtures : ordre, changement futur, échelle, trou exact et absence de fuite depuis les étiquettes. Deux exécutions, métriques et archive privée identiques.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_217_HYSTERESIS.md) · [Code](/research/s3r_exotic/hysteresis_h1_217.py) · [Métriques](metrics.json). Réserves 2022–26 intactes ; résultat exploratoire sans trading.

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.hysteresis_h1_217 --out exotic217
```
