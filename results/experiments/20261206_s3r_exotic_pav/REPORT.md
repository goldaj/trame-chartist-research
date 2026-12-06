# H1-146 · PAV

**Mieux épouser le passé ne prédit pas mieux l’heure suivante.** La projection sur des chemins monotones réduit l'erreur de reconstruction par rapport aux droites contraintes dans au moins un sens sur les **43 800 origines**. Elle ne modifie toutefois le sens de projection préféré que sur **1 445 cas (3,30 %)**. La direction de l'heure suivante se prédit moins bien : **55,33 % contre 55,71 %** pour CUT (−0,38 point, IC apparié mensuel 95 % [−0,60 ; −0,17]).

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT seul | 55,714 % | 0,245642 |
| CUT + projections monotones | 55,334 % | 0,245621 |
| CUT + projections sur ordre décalé | 55,543 % | 0,245574 |
| CUT + droites contraintes | 55,571 % | 0,245632 |

La flexibilité de la projection explique mécaniquement la reconstruction supérieure ; elle ne constitue pas un résultat prédictif. Le léger mieux en Brier descriptif n'est pas comparé avec intervalle et le témoin décalé fait mieux en Brier comme en précision. Pas de promotion. Fixture de fusion de blocs et contrôles de causalité, échelle, réflexion et plateau passés. Les rendements logarithmiques en bps sont arrondis à dix décimales pour les égalités ; la préférence compare les erreurs normalisées arrondies à douze décimales.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_146_PAV.md) · [Code](../../../research/s3r_exotic/pav.py) · [Agrégats](metrics.json). CUT reproduit au bit près et deux exécutions identiques octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.pav --manifest input-manifest.json --out exotic146`. Aucune réserve ni nouvelle source.
