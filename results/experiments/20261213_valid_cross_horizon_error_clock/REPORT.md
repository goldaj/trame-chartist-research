# VALID · Pas de difficulté commune H+1/J+1 détectée par la seule fréquence d’erreurs

[Protocole](PROTOCOL.md) gelé avant exécution. **1 819** mêmes jours avec trois fenêtres H+1 complètes, 60 blocs mensuels. TWIN et CUT au seuil natif ; la corrélation mesure l'association avec l'erreur TWIN, pas un score directionnel.

| Fenêtre de 24 CUT | Corrélation | IC 95 % mensuel | Non-hausse / hausse J+1 |
|---|---:|---:|---:|
| Jour cible (rétrospectif, interdit en entrée) | −0,009 | [−0,058 ; +0,041] | +0,036 / −0,046 |
| Fenêtre de 24 h arrêtée 1 h avant l’origine | −0,002 | [−0,044 ; +0,038] | +0,062 / −0,055 |
| Même fenêtre décalée de 24 h dans le passé | −0,011 | [−0,055 ; +0,031] | +0,037 / −0,052 |

Les petites associations descriptives par classe changent de signe ; la classe réelle n'est pas connue à l'origine. Même le contrôle de même jour ne montre pas de corrélation globale exploitable par simple taux. N'exclut ni dépendances non linéaires, ni autres mesures de surprise, ni l'intérêt d'une source indépendante. Cela aide à interpréter le [test des surprises horaires](../20261213_d1_hourly_surprise_color/REPORT.md), sans le reproduire. Aucun ajustement, aucun transfert de labels ni réserve. Exécution : `OPENBLAS_NUM_THREADS=1 python run.py` depuis une copie configurée avec les deux archives épinglées.
