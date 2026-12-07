# H1-394 BLOCKCLOCK — premier test BTC de la segmentation par blocs observés

[Protocole](../../../research/s3r_exotic/PROTOCOL_394_BLOCKCLOCK.md) · [Code](../../../research/token_grammar/blockclock_h1.py) · [Mesures](metrics.json)

| Bras | 43 800 origines, repli CUT | 10 655 origines ajustables |
|---|---:|---:|
| CUT | 55,7143 % | 56,9269 % |
| Trois segments de six blocs | 55,7197 % | 56,9473 % |
| Trois intervalles fixes d'une heure | 55,7101 % | 56,9088 % |
| Horloge fixe, durée totale identique | 55,7196 % | 56,9471 % |
| Durées seules | 55,7176 % | 56,9383 % |

11 878 origines éligibles et 15 mois comportant des origines ajustées. Face à CUT : **+0,0055 point** sur l'ensemble (IC95 mensuel **[−0,0195 ; +0,0305]**), 40 décisions changées. Le témoin à durée identique est à +0,0001 point près du candidat ; pas d'effet attribuable à l'arrivée par blocs. Brier 0,245646 contre 0,245642. 7 877 fragments arrondis à durée/prix nul sur 31 965 fragments ajustables ; cette résolution limite ce qu'on peut dire des frontières. Le score 56,95 % du sous-ensemble ne se compare pas au 55,71 % global.

Deux relectures CPU exactes. La fixture de marge a d'abord été corrigée pour contenir les 19 blocs nécessaires des deux côtés de la frontière, **avant** toute lecture du marché. Cache intégral pré-2022, pas de sélection du tronçon, pas de nouvelle requête, réserve fermée. Ne pas réoptimiser cette expérience ; un autre test, à une résolution réellement plus fine, exigerait une qualification préalable.
