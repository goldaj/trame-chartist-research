# H1-92 · KNOTWORD

**55,708 % contre 55,714 % pour CUT**. La pile qualifiée en monde artificiel ne procure pas d’avantage établi sur Bitcoin. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| KNOTWORD | 55,708 % | 0,245645 |
| Témoin file sans pile | 55,677 % | 0,245643 |
| Témoin ordre permuté | 55,672 % | 0,245649 |
| Fermetures imbriquées seules | 55,695 % | 0,245643 |

KNOTWORD – CUT : −0,006 point, IC mensuel apparié 95 % −0,064 à +0,055 point (2/5 années). KNOTWORD – file : +0,032 point (−0,023 à +0,086; 4/5); KNOTWORD – ordre permuté : +0,037 point (−0,022 à +0,095; 4/5). L'architecture peut retenir une différence de structure, sans avantage prouvé pour cette cible.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_92_KNOTWORD.md) : `fc6c4da2e7c72165586c579bd3d0e5b371ceed83`. Tests synthétiques : collision du socle BRAIDLOOP, pile et file différentes sur un mot connu, prix à échelle différente et prochain point invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.knotword --manifest input-manifest.json --out exotic92`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas réoptimiser la coupure de l’alphabet. Tester l’état encore ouvert à la clôture (composition et âge des motifs non appariés) face à la même file et à la seule somme des mouvements avant traitement.
