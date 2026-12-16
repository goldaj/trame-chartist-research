# GRAM — Trois champs suffisent pour composer les passages autour d’un centre fixe

Avec un centre choisi avant les deux blocs, leur **premier signe non nul**, leur **dernier signe non nul** et leur **nombre de passages** se composent exactement. On additionne les deux comptes et on ajoute un passage si le dernier signe non nul du premier bloc et le premier signe non nul du second sont opposés. Un bloc connu entièrement neutre ne crée pas de passage.

| Contrôle exhaustif | Résultat |
|---|---:|
| Coupures simples | 45 927 justes |
| Coupures doubles, deux parenthésages | 7 290 justes |
| Trajets où le compte précis est perdu si l’on plafonne à trois | 928 / 6 561 |
| Trajets où le signal « au moins trois » est perdu | 0 / 6 561 |

On peut saturer le compte à trois sans modifier le signal « au moins trois » utilisé dans le [test minute](../20261216_h1_m1_frozen_halfhour_center/REPORT.md). Si l'alphabet doit en plus connaître le signe de la dernière barre elle-même (qui peut être zéro), il faut le conserver séparément, ce n'est pas forcément le dernier signe non nul. Une barre absente est aussi différente d’une barre connue neutre : « +, zéro, + » donne zéro passage, mais une valeur manquante au centre peut cacher « +, −, + », donc deux passages.

Ce résumé ne permet pas de recalculer la traversée autour d’un nouveau centre commun choisi après fusion ; ce cas exige davantage d’information. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Test du centre non fixé](../20261216_gram_center_crossing_certificates/REPORT.md). Aucun test de marché.
