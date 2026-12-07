# D1-143 OVERTONE

**54,37 %**, sous TWIN (**54,52 %**) et son témoin à l'ordre inversé (**54,54 %**). Sur 1 826 clôtures cibles 2017–21, les quatre champs d'impulsions à espacement régulier changent 15 décisions (0,83 % de masse équilibrée), contre 11 pour les décalages irréguliers qui rendent le même score global (54,37 %). Δ vs TWIN −0,153 point (IC95 % par mois [−0,616 ; +0,282] points), une année gagnante sur cinq. Brier 0,247732 contre 0,247736, gain descriptif de 0,0015 % environ, pas une preuve de meilleur classement. Même si les 15 changements étaient tous corrects, le score resterait sous 70 % sur cette cohorte.

La fixture distingue les impulsions régulières d'un motif de même histogramme, et vérifie échelle, écart dans les dates et modification future. La représentation ne teste pas d'autres rythmes ni le couplage prix–volume. Quatre nouveaux champs, même Ridge et même seuil, TWIN reproduit exactement. Deux exécutions donnent les mêmes fichiers de métriques et de prédictions. Aucun rendu individuel public ; réserves 2022–26 fermées.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_143_OVERTONE.md) · [Code](/research/s3r_d1/overtone_d1_143.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.overtone_d1_143 --out daily143
```
