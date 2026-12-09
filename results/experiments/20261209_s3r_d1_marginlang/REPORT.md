# D1-781 · MARGINLANG

**Favoriser les grands mouvements pendant l’entraînement n’aide pas ces deux grammaires.** Les seuils de direction n’ont pas été déplacés : tous les jours 2017–21 sont évalués avec la cible habituelle, même pour les petites variations. Les échelles des labels d’entraînement sont rendues comparables.

| Même MONITOR ; TRAIN 2013–16 | POLYBEAT | ODDLETTER |
|---|---:|---:|
| Signe ordinaire | 53,360 % | 53,732 % |
| Signe × amplitude plafonnée | 53,115 % | 53,325 % |
| Signe favorisant les petits mouvements | 53,698 % | 54,232 % |
| Signe + classe neutre pour les petits mouvements en TRAIN | 53,869 % | 53,504 % |
| TWIN | 54,521 % | 54,521 % |

Le bras déclaré perd **0,245 point** face au signe ordinaire pour POLYBEAT (IC 95 % par blocs mois [−1,070 ; +0,537]). Sur ODDLETTER, il perd **0,407 point** (IC [−0,715 ; −0,169]). Le témoin favorisant les petites variations se rapproche davantage de TWIN, mais ne le bat pas. En TRAIN long la médiane de l'amplitude des rendements est proche de **1,4 % en log** pour les deux grammaires, contre 1,0 % sur 2015–16. Ces comparaisons ne permettent pas d'écarter le réapprentissage sur d'autres labels intermédiaires, et n'optimisent aucun seuil sur MONITOR.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/marginlang_d1_781.py). Deux sorties identiques (agrégats et prédictions privées). La direction d'origine et le corps de la grammaire n'ont pas changé ; aucune nouvelle grammaire comptée. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/marginlang_d1_781.py local_marginlang
```
