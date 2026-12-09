# H1-847 · INFIXSTRESS

**Une substitution de signe qui conserve l’accent central ne bat pas CUT.** Deux triplets successifs conservent les signes aux extrémités, changent le signe central, et gardent le maximum de volume au milieu. La fixture montre qu’une substitution avec accent déplacé reste une substitution mais ne ferme pas la règle principale. Un suffixe ne change pas la preuve déjà émise.

Sur **43 795 heures appariées**, 2017–21 : **8 771 fermetures à la minute (20,03 %)**, médiane 17 min ; **514** fermetures à 5 min, où il n'existe qu’un seul mot de six barres dans la fenêtre. TRAIN court **17 416** origines et 510 fermetures, TRAIN long **34 619** origines et 1 065 fermetures.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Accent central conservé M1 | 8771 | 55,683 % | 55,710 % |
| Accent central déplacé M1 | 15940 | 55,643 % | 55,738 % |
| Substitution sans accent | 35496 | 55,718 % | 55,663 % |
| Accent central conservé 5 min | 514 | 55,720 % | 55,714 % |

BA sur 43 800 origines, fenêtres invalides et fragments ouverts sur CUT. Principal : **105 décisions modifiées**, écart de **−0,004 point** (IC mensuel apparié [−0,041 ; +0,032]). Le déplacement d’accent donne un chiffre nominalement supérieur avec TRAIN long (+0,024 point face à CUT), sans gain établi ; les supports de fermeture diffèrent. Aucune conclusion de rentabilité, aucun ordre, réserve 2022–26 fermée, or non testé et aucune donnée prix ou prévision individuelle publiée.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/infixstress_h1_847.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/infixstress_h1_847.py <sortie>`.
