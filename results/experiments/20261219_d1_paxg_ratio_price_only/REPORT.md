# BTC en PAXG : la différence vient surtout des petits mouvements
[Protocole prix seul](PROTOCOL.md) · [Code](gate.py) · [Agrégats](aggregate.json). 457 clôtures communes octobre 2020–décembre 2021, empreintes inchangées et 31/31 clôtures d’octobre par paire concordantes avec l'archive à checksum. Le [contrôle OHLCV](../20261219_d1_paxg_ratio_extended_source/REPORT.md) reste refusé : **aucun volume n'entre dans ce calcul**.

| Période | Signes différents entre BTCUSDT/PAXGUSDT et 1/PAXGBTC | Écart médian de niveau |
|---|---:|---:|
| Octobre–décembre 2020 | 6/91 | 8,44 pb |
| 2021 (liaison du nouvel an incluse) | 10/365 | 6,28 pb |
| Total | **16/456 (3,51 %)** | 6,59 pb |

**12/36 (33,33 %) des signes diffèrent quand le mouvement synthétique ne dépasse pas 25 pb**, contre **4/420 (0,95 %) au-delà**. Le résultat d'octobre seul (5/30) ne se généralise donc pas à tous les mois, mais le changement de cible reste non négligeable près de zéro. Par rapport à BTCUSDT, 34 signes diffèrent après division par PAXGUSDT et 39 après inversion de PAXGBTC. Aucune conclusion sur une vraie parité dollar ou une occasion d'arbitrage : ces clôtures peuvent être des dernières transactions non simultanées. Ne pas substituer PAXG aux années sans cotation, ni remplacer les labels Bitstamp BTC/USD.

Deux sorties identiques : `python gate.py ARCHIVES_OCTOBRE` dans le dossier des trois réponses JSON. Aucune performance prédite, aucun prix brut ni accès réserve.
