# VALID — Volume H+1 : atteindre 60 % demanderait de bloquer presque toutes les mauvaises bascules en 2020

Le correcteur par concentration gagne 287 et 698 heures où il corrige CUT, mais en dégrade 288 et 665. L’audit d’agrégats détermine les tailles de classes grâce aux scores équilibrés de quatre bras. Comme la répartition des corrections par classe n’est pas unique, les bornes la conservent.

| Lot | BA observée | BA si l’on supprime toutes les mauvaises bascules en gardant les bonnes | Mauvaises bascules à supprimer pour atteindre 60 %, si aucune bonne n’est bloquée |
|---|---:|---:|---:|
| 2020 | 56,811 % | 60,008–60,204 % | **271 à 288 sur 288 (94–100 %)** |
| 2021 | 54,201 % | 61,688–61,888 % | **501 à 516 sur 665 (75–78 %)** |

Le seuil est arithmétiquement accessible pour ce menu restreint si l’arbitre connaît déjà la réponse et choisit en priorité les erreurs dont le poids par classe est le plus élevé. Ce n’est pas un seuil atteint par le correcteur causal. En 2020, la marge est trop étroite pour miser sur un veto imparfait : le volume ne mérite un nouveau test que si un signal distinct permet de distinguer les bonnes et les mauvaises bascules, ou fournit d’autres corrections. Aucun fit ni réserve ouverte.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json) · [Backtest source](../20261216_h1_volume_burst_relocation/REPORT.md).
