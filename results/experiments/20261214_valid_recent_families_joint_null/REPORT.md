# VALID : le placebo à votes joints tient enfin les chevauchements constants

| Horizon | Origines activables | Erreurs couvertes | Oracle réel (%) | Médiane indépendante | Médiane jointe mois/direction | Jointe + horaire/jour p05 / médiane / p95 |
|---|---:|---:|---:|---:|---:|---:|
| H1 | 1413 | 687 | 61.645 | 63.295 | 61.213 | 60.898 / 61.200 / 61.517 |
| D1 | 236 | 104 | 84.267 | 85.647 | 83.968 | 82.297 / 83.412 / 84.795 |

Les votes sont déplacés en bloc : fréquence de chaque motif (0 à 7), ensembles d’activation et couverture sont conservés en compte, pas en dates. Le second contrôle ajoute les quarts de journée à H+1 et le jour de semaine à J+1. Une partie de l'écart de l'ancien placebo peut donc venir des recouvrements entre experts ; le solde ne mesure toujours pas le pouvoir de choisir avant les réponses. Comparaison exploratoire, aucun mécanisme de trading ni réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json) · [ordre des six scripts d'entrée](../20261214_valid_recent_families_exact_oracle/REPORT.md).
