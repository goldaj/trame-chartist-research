# VALID · Comprimer les votes ne rend pas les corrections prévisibles

Protocole préalable 066ceaa2ca8884599dd9938188ef634e427d467d. Menu de 209 experts, 685 cas d'apprentissage et 1 030 désaccords MONITOR sur 1 095 jours, sans réserve. Un seul seuil, le choix peut changer à chaque origine. Les axes non supervisés expliquent 34,62 % de la variance à 4 axes, 47,24 % à 12 ; cela ne signifie pas qu'ils expliquent la direction.

| Représentation du routeur | Précision équilibrée |
|---|---:|
| TWIN gelé | 55,062 % |
| Sens, marge et nombre de votes | 54,105 % |
| + 4 axes appris sur les vrais votes | 54,276 % |
| + 4 axes, coactivations permutées en TRAIN | 54,695 % |
| + 12 axes appris sur les vrais votes | 52,027 % |
| + 12 axes, coactivations permutées en TRAIN | 51,546 % |

Avec quatre axes réels, 50 changements, 21 réparations et 29 dégradations ; AUC 0,522 contre 0,513 pour les champs simples et BA inférieure au témoin à budget égal en médiane (54,459 %). Le plafond libre après coup reste 97,686 % et ne mesure aucune de ces règles. Par rapport à la distance sur toutes les signatures, la compression varie moins brutalement mais ne fait pas mieux que conserver TWIN. À 12 dimensions les corrections ne couvrent pas les dommages, sans raison de retoucher le seuil ou d'interpréter le classement du témoin permuté comme une recette. Aucun résultat unitaire ni réserve.
