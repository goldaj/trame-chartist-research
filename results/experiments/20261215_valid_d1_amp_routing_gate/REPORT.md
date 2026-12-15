# VALID J+1 : l’amplitude prévue ne départage pas les désaccords

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont](../20261215_d1_preq_twin_factorization/REPORT.md). Les résultats ci-dessous concernent Intervalles, fixé au protocole ; Volume signé est un diagnostic non primaire dans le JSON.

| Cohorte | TWIN | Bascule sur grande amplitude | Réparations / dégradations | Bascule sur faible confiance TWIN |
|---|---:|---:|---:|---:|
| 2018–19 | 51,32 % | 51,03 % | 24 / 26 | 49,90 % |
| 2020–21 | 56,32 % | 54,92 % | 27 / 34 | 55,47 % |

En 2020–21, le score est à −1,39 point de TWIN avec amplitude, IC apparié **[−4,28 ; +1,01]**. Pondérer l’amplitude par TWIN ou par le multinomial natif donne les mêmes compteurs, sans amélioration. La version faible confiance ne confirme aucun gain non plus. Les trois portes utilisent les 90 derniers désaccords observables, sans leur donner de labels, mais leurs budgets réalisés diffèrent (50–72 puis 59–61 bascules). En 2020–21, l’oracle sur **tous** les désaccords atteindrait 76,10 %, mais la porte de grande amplitude limite son propre oracle à **59,81 %** : elle laisse hors champ trop de réparations potentielles. Ce plafond avec les réponses n’est pas un score de prévision. Réserve 2022–2026 fermée.
