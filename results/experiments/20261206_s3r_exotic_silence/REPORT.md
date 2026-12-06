# H1-85 · SILENCE

**55,644 % contre 55,714 % pour CUT**. L'ordre des minutes plates bat son témoin permuté, mais ne fait pas mieux que CUT et ne bat pas clairement la simple mesure d'activité. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Socle activité | 55,619 % | 0,245676 |
| SILENCE | 55,644 % | 0,245680 |
| Frugal, durée plate finale | 55,634 % | 0,245675 |
| Témoin ordre | 55,463 % | 0,245699 |

SILENCE – CUT : −0,070 point, IC mensuel apparié 95 % −0,223 à +0,080 point (0/5 année). SILENCE – activité : +0,025 point (−0,054 à +0,103; 3/5). SILENCE – ordre : +0,181 point (+0,044 à +0,323; 4/5), borne corrigée +0,033 point. Retirer l'ordre dégrade le jeton, mais cela ne montre pas que l'ordre vaut mieux que son omission ou que l'ancre.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_85_SILENCE.md) : `a0b9070986998125afee024708c589bdc9fc45ea`. Tests synthétiques : séquences plates et sorties signées, fermeture invariante à une modification future, lacune neutralisée, échelle de prix/volume. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.silence --manifest input-manifest.json --out exotic85`. Aucun prix ou cas unitaire publié.

**Suite** : distinguer une clôture qui ne bouge pas malgré de l’activité de celle qui ne bouge pas faute de volume observé. Tester le recouvrement local prix-volume et des témoins à mêmes volumes sans le même alignement.
