# D1-152 FERMATA

**54,04 %** pour la pause commune prix-volume, sous **54,52 %** pour TWIN, au niveau de la pause prix seul (**54,04 %**) ; témoin volume tourné **53,67 %**. Δ vs TWIN −0,483 point, IC95 % apparié mensuel [−1,322 ; +0,331], une année favorable sur cinq, 58 décisions changées. Brier 0,247728 contre 0,247736, écart descriptif minime. La masse des changements (3,20 %) ne permet pas de viser 70 % même s'ils étaient tous corrects.

Le test laisse trois heures de part et d'autre de la pause et cherche une confirmation par le volume, mais ce dernier ne se distingue pas de façon robuste du prix seul. 1 826 clôtures 2017–21 ; mêmes quatre champs et même seuil. TWIN est reproduit exactement. Deux exécutions, métriques et archive privée identiques ; fixtures limites de pause et longueur ex aequo, niveau plat, échelle, écart horaire et futur. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_152_FERMATA.md) · [Code](/research/s3r_d1/fermata_d1_152.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.fermata_d1_152 --out daily152
```
