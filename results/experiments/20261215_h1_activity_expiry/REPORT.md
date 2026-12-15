# H+1 · L’activité et l’horloge ne donnent pas la même fraîcheur

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| Délai d'activité, lecture réelle | 56,698 % | 53,917 % |
| Délai civil | 56,653 % | 53,872 % |
| Activité avec garde civile 25 min | 56,741 % | 53,825 % |
| Délai d'activité et lecture en mouvements | 56,594 % | 53,768 % |

Environ 14,20 % puis 9,30 % des annulations de l’horloge active portent sur un signe vieux de plus de quinze minutes. La garde hybride change les émissions sur 939 puis 281 fenêtres. Cela ne se traduit pas par un gain directionnel stable : bras actif vs CUT −0,121 puis +0,104 point, IC95 % chevauchant zéro. Les événements s’accumulent sur des fenêtres qui se chevauchent et ne sont pas un nombre d’observations indépendantes. Remplacer des minutes par des mouvements à dates d’annulation identiques n’améliore pas le bras actif.

[Protocole](PROTOCOL.md) fixé à `15ff6d3c7f525772016905c70005a8d0d256270e`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. 8 755 dates TRAIN, pas de trous remis à zéro, fixtures passées. Aucune réserve ouverte.