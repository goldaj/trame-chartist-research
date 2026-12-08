# D1-595 TYPEDSTACK : autoriser le croisement change la syntaxe, pas la prévision

Une mèche ferme un motif ouvert par un corps du même signe. Une grammaire stricte ne peut pas sauter le motif le plus récent ; une permissive le peut. Le troisième bras vérifie le choix logiciel qui autorise ou non les paires dans la même barre, où aucune chronologie interne n'est connue. La syntaxe est calculée sur la fenêtre close, sans inventer la fermeture des motifs restants.

| Bras | Direction J+1 équilibrée | Brier |
|---|---:|---:|
| Pile stricte, fermeture avant ouverture | 53,749 % | 0,247749 |
| Saut jusqu'au dernier motif compatible | 53,529 % | 0,247744 |
| Pile stricte, ouverture d'abord dans la barre | 53,817 % | 0,247822 |
| Marges seules | 53,597 % | 0,247772 |
| TWIN intact | 54,521 % | 0,247736 |

Sur 1 706 fenêtres ajustables, autoriser le saut produit 15 370 paires contre 10 079 (+52,5 %), change 1 629 appariements de fenêtre (95,5 %) et seulement 51 décisions. L'écart en faveur de la pile stricte vaut +0,220 point, IC 95 % [−0,497 ; +0,985] ; écart face à TWIN −0,771 point [−2,039 ; +0,433]. Inverser le traitement intrabar change les paires de toutes les fenêtres ajustables sans gain établi. Les différentes syntaxes ne constituent pas une preuve de signal.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/typedstack_d1.py). Rejeu : `python research/token_grammar/typedstack_d1.py daily595/a` avec dépendances projet et BLAS mono-thread. Fixtures de croisement, simultanéité, préfixes immuables et futur altéré ; deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, TWIN comparable. Aucun accès aux réserves ni marchés.
