# J+1 : corriger la fréquence des votes ne suffit pas pour battre TWIN

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [cohortes et scripts amont](../20261215_d1_preq_transition_only/REPORT.md). Les probabilités des modèles complets et le score du token exact restent inchangés ; seule leur conversion en décision de direction change.

| Cohorte / grammaire | Seuil 0,5 | Médiane des 90 prévisions précédentes | Seuil appris sur les 90 résultats déjà clos | TWIN |
|---|---:|---:|---:|---:|
| 2018–19 / Intervalles | 48,38 % | 46,83 % | 47,93 % | 51,32 % |
| 2018–19 / Volume signé | 48,58 % | 49,17 % | 49,03 % | 51,32 % |
| 2020–21 / Intervalles | 53,26 % | 54,37 % | 52,92 % | 56,32 % |
| 2020–21 / Volume signé | 51,61 % | 53,50 % | 51,61 % | 56,32 % |

En 2020–21, la médiane ramène Intervalles de **75,92 % à 55,81 %** de votes hausse, corrige 143 erreurs de TWIN et en crée 153. Le +1,11 point contre le seuil natif reste incertain (IC apparié par mois **[−1,19 ; +3,27]**) et le delta contre TWIN reste négatif à **−1,94 point** [−6,68 ; +2,65]. Le seuil supervisé ne fait pas mieux. Sur 2018–19 l’AUC brute n’est que de 0,463 et 0,466 pour les deux grammaires ; rééquilibrer le nombre de votes ne recrée pas un classement des probabilités qui sépare hausses et baisses. Mutation des étiquettes futures sans changement de la décision déjà émise : test passé. Réserve 2022–2026 fermée.
