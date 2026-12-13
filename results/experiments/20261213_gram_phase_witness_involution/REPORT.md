# GRAM : appariement local ne garantit pas permutation globale

[Protocole avant essai](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`.

| Témoin parmi 729 mots / 195 fibres | Images distinctes | Mots inchangés | Images à préimages multiples |
|---|---:|---:|---:|
| Premier échange admissible | 625 | 41 | 103 |
| Appariement de rangs dans la fibre | 729 | 81 | 0 |

Les deux respectent signes, durées et occupation de première moitié **cas par cas**. Seul le second est une involution, préservant les fréquences dans ce corpus exhaustif uniforme. Il change 648 mots contre 688 par le premier témoin : le prix de la bijection au niveau de ce corpus est 40 modifications de moins. Dans un échantillon de marché inégalement peuplé, même une involution de l'espace des mots ne préserve pas les fréquences observées. Pour le faire sans information future, il faudrait définir une permutation dans un bloc historique clos ou échantillonner une loi de référence ajustée en TRAIN, puis mesurer l'écart de fréquences sur MONITOR sans retoucher le témoin. Le [pilote D1](../20261213_d1_phase_matched_runs/REPORT.md) ne revendique pas ce contrôle global ; aucun résultat n'est modifié. Fixture synthétique sans score marché.