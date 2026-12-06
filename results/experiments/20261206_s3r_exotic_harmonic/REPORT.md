# H1-97 · HARMONIC

**55,677 % contre 55,714 % pour CUT**. Faire interagir les courbures correspondantes des deux dernières heures ne bat ni CUT ni le témoin à positions décalées. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Additif (deux formes sans interaction) | 55,689 % | 0,245642 |
| HARMONIC | 55,677 % | 0,245642 |
| Déphasage de l’heure précédente | 55,708 % | 0,245647 |
| Frugal, produit moyen | 55,689 % | 0,245642 |

HARMONIC – CUT : −0,038 point, IC mensuel apparié 95 % −0,120 à +0,038 point (1/5 années). HARMONIC – additif : −0,012 point (−0,096 à +0,061; 2/5). HARMONIC – phase : −0,031 point (−0,113 à +0,055; 1/5). L'ajout frugal ne change pas la suite des directions sur la cohorte. 60 % non atteint.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_97_HARMONIC.md) : `848e248bf35764b3a4e95136494120b6bdb673a6`. Tests synthétiques : alignement et anti-alignement, marginales conservées par rotation, échelle et futur invariants, absence d’une minute sur l’une ou l’autre heure. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.harmonic --manifest input-manifest.json --out exotic97`. Aucun prix ou cas unitaire publié.

**Suite** : passer de la courbure à l’accélération relative. Tester la forme des séquences où des déplacements d’abord lents s’accélèrent vers une extrémité de plage, contre une accélération déplacée sans modification du net ou de la variation.
