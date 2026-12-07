# H1-440 · EDITGRAMMAR : six mots reconnaissables, aucun gain directionnel

La distance d’édition retrouve un mot lorsque son rythme est légèrement déplacé sur les contrôles synthétiques. Sur les données, elle attribue un prototype unique à 20 858 des 43 056 fenêtres ajustées (48,44 %, contre 45,04 % sans déformation), le plus souvent à l’un des deux mots alternés. Les égalités ne sont pas départagées dans ce décompte ; le modèle reçoit les six coûts.

| Bras | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Distance d’édition | 55,633 % | 0,245575 |
| Sans déformation | 55,651 % | 0,245573 |
| Ordre permuté et inventaire intact | 55,649 % | 0,245579 |
| Marges seules | 55,613 % | 0,245578 |

Sur 43 800 origines, −0,081 point contre CUT (IC apparié par mois [−0,215 ; +0,056]) et −0,017 point face à la lecture sans déformation. Le léger mieux en Brier est aussi présent dans les témoins, donc non attribuable à l’édition de phrases. Deux répliques identiques, collision, invariance à l’échelle et à la bougie masquée vérifiées. Pas de nouveau seuil ajusté, réserve fermée.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/editgrammar_h1.py), [agrégats](metrics.json). `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/editgrammar_h1.py exotic440/a`. Entrées et repère épinglés par empreinte, aucune sortie par cas publiée.
