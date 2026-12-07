# D1-149 QUILT

**53,66 %** pour les coutures de rang prix-volume, sous **54,52 %** pour TWIN, au-dessus des contrôles volume décalé (**52,72 %**) et amplitude seule (**51,95 %**). Δ vs TWIN −0,864 point, IC95 % apparié mensuel [−2,433 ; +0,647] points, une année gagnante sur cinq. Même les comparaisons aux témoins ne passent pas la borne unilatérale simultanée. Brier 0,247784 contre 0,247736. Les 235 décisions modifiées couvrent 12,80 % de masse équilibrée ; insuffisant pour les 70 % même si toutes sont corrigées.

Même heure de référence et même nombre de champs pour les trois bras ; la concordance de rang ne teste pas la direction du flux initiateur, seulement des volumes agrégés. 1 826 clôtures 2017–21 ; fixtures : rotation et distinction à marges fixes, futur, échelle et trou. TWIN est reproduit exactement. Deux exécutions, métriques et archive privée identiques ; réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_149_QUILT.md) · [Code](/research/s3r_d1/quilt_d1_149.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.quilt_d1_149 --out daily149
```
