# VALID · Quatre grammaires d’annulation apportent peu au menu H+1

| Oracle rétrospectif qui connaît les réponses | 2020 | 2021 |
|---|---:|---:|
| CUT + neuf experts volume | 59,345 % | 56,566 % |
| + retours seuls | 59,345 % | 56,566 % |
| + FIFO, LIFO et deux horloges d'expiration | 59,551 % | 56,669 % |

Les quatre grammaires ajoutent 18/9 réparations (0,206/0,103 point), qui ne viennent pas du simple bloc de retours. 15 décisions de modèle distinctes au sens de 15 signatures complètes pour le menu final, mais le chevauchement reste important. Le mouvement des frontières et des champs n'a pas apporté assez de désaccords utiles : même en choisissant sans aucune erreur le meilleur expert à chaque heure, ce menu reste sous 60 %. Ne pas comparer ce plafond restreint au grand oracle multisources sans expliciter la taille du menu.

[Protocole](PROTOCOL.md) fixé à `19792f6a3b719ec1d929f14f53dfd064e4310424`, [mesures](metrics.json), [code et dépendances épinglées](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_h1_volume_budget_carry/check.py ../20261215_h1_volume_budget_training_depth/check.py ../20261215_h1_cancellation_fifo_lifo/check.py ../20261215_h1_activity_expiry/check.py`. Égalité stricte des temps/cibles/seuils et repli vérifiés. Aucune réserve ni publication par heure.