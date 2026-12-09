# H1-852 · MEDIANCOMMON

Le témoin à cinq minutes de [MEDIANBRAID H1-822](../20261209_s3r_exotic_medianbraid/REPORT.md) ne produisait que trois fermetures. En donnant aux deux résolutions **le même recul de 30 minutes** puis 30 minutes pour observer un changement, le 5 min ferme 1 215 fois. Comparaison permettant de séparer les deux effets dans cette nouvelle configuration :

| Même support de 43 800 origines | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| CUT | — | 55,714 % |
| Médianes minute, observation chaque minute | 6 559 | 55,709 % |
| Mêmes médianes minute, observation toutes les 5 minutes | 1 121 | 55,706 % |
| Médianes de bougies 5 min, mêmes instants | 1 215 | 55,736 % |
| Minute, premier entre-deux sans inversion | 36 666 | 55,753 % |

Passer de 30 à 6 opportunités retire **82,9 %** des fermetures avec le calcul des médianes inchangé. À horloge identique, la construction M5 en rétablit **8,4 %** par rapport aux médianes minute échantillonnées sur cette horloge. Les tokens restants ne sont pas nécessairement les mêmes. Pour le candidat déclaré, −0,006 point contre CUT (IC 95 % mois [−0,071 ; +0,055]), 147 décisions différentes et aucun gain établi. Avec 35 044 heures plutôt que 17 524, ce candidat gagne 0,013 point nominalement et reste sous CUT. Les scores nominaux des témoins ne remplacent pas le repère.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/mediancommon_h1_852.py). Deux répliques identiques des agrégats et sorties privées. Fixture : inversion nécessaire, passés figés même avec suffixe, perte d'observation sur horloge plus rare. Réserve 2022–26 fermée. Commande :
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/mediancommon_h1_852.py local_mediancommon
```
