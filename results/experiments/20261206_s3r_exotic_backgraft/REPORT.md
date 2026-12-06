# H1-165 · BACKGRAFT

**La prévision journalière précédente apporte un petit écart exploratoire, non confirmé.** Sur 43 800 origines, **55,761 %** contre **55,714 %** pour CUT (+0,047 point ; IC apparié mensuel 95 % [−0,066 ; +0,158]). Quatre années devant CUT, mais trois devant le simple signe quotidien connu et aucune borne corrigée positive. 699 décisions changent. Référence inchangée.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé | 55,714 % | 0,245642 |
| Prévision TWIN avec âge et interaction | 55,761 % | 0,245551 |
| Prévision TWIN retardée d'un jour | 55,666 % | 0,245580 |
| Signe journalier déjà résolu | 55,670 % | 0,245648 |

43 776 origines admissibles et 43 034 ajustables. On convertit le jour cible en jour d'émission en soustrayant 24 h et on écarte strictement les émissions à l'origine H1. Fixtures de minuit, trou et mutation future. Deux références épinglées, réexécution bit à bit. Aucun gain promu, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_165_BACKGRAFT.md) · [Code](../../../research/s3r_exotic/backgraft.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.backgraft --out exotic165`. Reconstituer auparavant CUT H1-54 et TWIN D1-38.
