# D1-786 · ORDEREXCHANGE

Des groupes de trois barres s’échangent leurs ordres de rang entre deux canaux : le rendement reprend la permutation qui décrivait le volume, et le volume reprend celle du rendement. En M1, la première occurrence ferme **1 583 jours sur 1 826 (86,7 %)**. La direction atteint **53,708 % contre TWIN 54,521 %**, soit **−0,813 point** (IC 95 % par blocs mois [−3,056 ; +1,498]). Le candidat change 420 décisions (23,0 %), sans gain établi.

| Coupe | Émissions | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| Échange exact M1 | 1 583 | 53,716 % | 53,708 % |
| Conservation des ordres M1 | 1 551 | 52,233 % | 54,673 % |
| Volume décalé d’un bloc M1 | 1 523 | 51,393 % | 53,648 % |
| Échange exact M5 | 737 | 53,699 % | 53,351 % |
| TWIN | — | 54,521 % | 54,521 % |

Le témoin sans échange avance de 0,153 point nominal sur TWIN en TRAIN long, mais tombe à 52,233 % en TRAIN court ; ce n’est pas une preuve d’amélioration. L’échange émet après 119 minutes en moyenne en M1 contre 179 en M5, où le choix de blocs fixes donne cinq fois moins d’occasions. L'échange M1 passe de 243 à 506 clauses TRAIN sans gain de direction ; Brier nominal 0,247436 contre 0,247736 pour TWIN.

[Protocole](PROTOCOL.md) prépublié (`fadde49d3c267eaf786a43a462048179dec44a64`), [code et fixtures](../../../research/token_grammar/orderexchange_d1_786.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`3661fa5a50ba975f0bb48eb5dd4db104314620ddca18fd5fb7db2a03c429f763`) et des prédictions privées (`e405563fe0820110aeb833d25672d06527c0627f10deadc44a757f9f7dcff7af`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.orderexchange_d1_786 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
