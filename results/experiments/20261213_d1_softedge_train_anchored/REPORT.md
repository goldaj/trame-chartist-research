# SOFTEDGE : enlever le biais de seuil ne sauve pas le signal

Sur les **1 826 mêmes jours** Bitstamp BTC/USD 2017–21, les quatre bras historiques sont reproduits. Pour chaque pli, on restaure l’interception de la cible binaire avec la moyenne TRAIN, puis on remet la pente à l’échelle avant tout bornage ; aucune observation de score ne choisit cette transformation. La fréquence binaire TRAIN reste le seuil.

| Bras | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | .247736 | — |
| Uniforme historique, non corrigé | 52,016 % | .247889 | 131 / 202 |
| Uniforme corrigé | 54,521 % | .247736 | **0 / 0** |
| SOFTEDGE historique | 52,750 % | .248299 | 107 / 133 |
| SOFTEDGE corrigé | 52,198 % | .248636 | 90 / 132 |
| Amplitudes tournées, corrigées | 52,495 % | .248447 | 100 / 138 |

Le témoin uniforme n'ajoute aucune information et redevient exactement TWIN : la perte apparente de **2,505 points** provenait du changement d’échelle autour du mauvais point fixe. Pour SOFTEDGE, la correction donne **−2,322 points** face à TWIN (IC apparié mensuel [−3,843 ; −0,937]) et −0,296 point face à la rotation (IC [−2,123 ; +1,485]). Le recentrage seul et le recentrage suivi de remise à l'échelle donnent les mêmes décisions ; le premier Brier vaut .248312. Aucun cas n'est borné. Résultat : le biais de seuil du témoin était réel, mais ne suffisait pas à expliquer la faiblesse du signal pondéré. Ce n'est pas une réfutation de toute fonction de perte.

[Protocole avant analyse](./PROTOCOL.md), [code](./check.py), [résultats et SHA](./metrics.json). Contrôle de linéarité synthétique et précontrôle UTC exécutés ; pas de réserve ni de sorties individuelles. Rejeu depuis la racine avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python results/experiments/20261213_d1_softedge_train_anchored/check.py`.
