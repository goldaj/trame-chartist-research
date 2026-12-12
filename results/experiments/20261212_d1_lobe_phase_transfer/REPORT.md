# J+1 · Les phases de lobe ne dépassent pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py). **1 826 origines appariées**, 60 mois UTC, référence TWIN reproduite, aucun accès réservé. Les lobes des retours horaires sont fermés au plus tard au minuit de l'origine, sans attendre la première bougie du lendemain.

| Bras | BA | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| TWIN + marges | 53,571 % | 0,248012 | 105 / 122 |
| Marges + ordre réel | **53,648 %** | 0,248159 | 117 / 132 |
| Marges + amplitudes tournées dans chaque lobe | 52,639 % | 0,248103 | 138 / 172 |

Phase vs TWIN **−0,873 point**, IC apparié mensuel 95 % **[−2,403 ; +0,595]** ; phase vs marges **+0,076 [−0,776 ; +0,883]** ; phase vs rotation **+1,009 [−0,399 ; +2,440]**. Au moins une paire dans 1 327 jours réels et 1 307 jours tournés, donc taux d'activation proches mais non identiques. Battre le témoin d'ordre en estimation ponctuelle ne bat ni le repère ni son score de probabilité ; aucune promotion. Résultat complémentaire, pas une réplique indépendante de l’[échec H+1](../20261212_h1_lobe_phase_ablation/REPORT.md), car les horizons partagent l'historique.

Pour rejouer, copier le [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py) en `twin_input.py`, faire pointer PYTHONPATH vers la racine et ce lecteur, lancer `python check.py` en CPU un fil depuis le cache BTC épinglé. Clôtures UTC, invariance du passé et conservation de l'histogramme du témoin contrôlées. Ni prix ni décisions individuelles publiés.