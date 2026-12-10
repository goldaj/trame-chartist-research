# VALID · Six cycles quotidiens à relire après l’erratum d’horloge
D1-864 à D1-869 reconstruisaient les jours à partir de timestamps de clôture utilisés comme ouvertures. La fenêtre s’arrêtait une heure trop tôt sans lire le futur. La cible J+1 et TWIN ne changent pas. Le [contrat UTC](../20261210_gram_close_contract/REPORT.md) rend cette conversion explicite.

| Cycle | Émissions avant / après correction | Première durée ou indicateur différent |
|---|---:|---:|
| D1-864 RANKTEAR | 1 199 / 1 267 | 1 119 |
| D1-865 TWOPARSE | 2 / 2 | 2 |
| D1-866 TWOPARSE-OPEN | 1 826 / 1 826 | 0 (1 402 contenus différents) |
| D1-867 HULLGATE | 297 / 289 | 371 |
| D1-869 LATTICEGATE | 1 448 / 1 476 | 1 285 |

Sur D1-868, polygone et triangle restent identiques par date sous l’heure corrigée aux trois arrondis testés (289, 288 et 291 fermetures respectivement). Aucun des scores n'a été recalculé dans ce diagnostic. Les scores originaux restent ceux du découpage réellement utilisé, pas des agrégats UTC corrigés. Priorité au re-test LATTICEGATE, même tête et mêmes partitions.

Diagnostic reproductible : `PYTHONPATH=. python research/trame_parallel/valid_daily_clock_sweep.py`. Deux répétitions identiques, aucun ajustement et aucune réserve ouverte.
