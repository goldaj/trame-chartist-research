# Le taux réel à 10 ans ne rend pas CUT plus fiable sur ce lot
**8 561 heures MON en 2021**, 246 observations distinctes de taux, pente ajustée une fois sur 8 633 heures (248 observations) de 2017. Le choc de taux réel ne modifie **aucune des directions** quand il ne module que la force de CUT, et le Brier est pratiquement inchangé, légèrement plus haut. Variante additive + modulation : **53,693 %** contre **53,796 % CUT**, 169 directions changées. La précision équilibrée de CUT en 2021 sans sous-échantillonnage reste **53,807 %**.

| Sur le même lot | Précision équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 53,796 % | 0,248197 |
| Choc additif | 53,704 % | 0,248295 |
| Module de confiance seul | 53,796 % | 0,248198 |
| Fusion additive + module | 53,693 % | 0,248299 |
| Module retardé d'une édition | 53,796 % | 0,248280 |
| Module âge, sans valeur du taux | 53,796 % | 0,247927 |

Le Brier de la modulation par le taux varie de **+0,00000094** contre CUT, IC95 % **[−0,00000007 ; +0,00000198]**. L'âge seul améliore le point estimé dans les deux semestres mais son IC global **[−0,000647 ; +0,000121]** recouvre zéro. Aucun gain prouvé, même comme calibration. Un multiplicateur positif peut changer la confiance sans changer la classe : ce résultat ne vaut donc pas validation de direction. La fusion, qui peut vraiment changer la décision, ne bat pas le socle.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Garde simulée 06 h UTC le lendemain, traversée de la rupture neutralisée, deux replays identiques sur fichiers du Trésor épinglés. Aucun prix, ordre ou accès à la réserve.
