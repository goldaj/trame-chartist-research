# H1-513 OCTAVESWITCH
L'alternance des huit derniers corps choisit à l'avance si les huit heures suivantes seront découpées en unités d'une ou deux heures. [Protocole](PROTOCOL.md) gelé avant calcul (`a175be9`). 43 800 origines, 43 056 ajustables. Les deux heures sont choisies 58,86 % du temps contre 58,81 % avec un préfixe retardé de 24 h. Les décisions de résolution diffèrent dans 48,44 % des fenêtres ; les mots diffèrent dans 48,33 %. Ce témoin conserve donc presque exactement la fréquence de chaque résolution sans sélectionner les mêmes fenêtres.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Choix causal du préfixe | 55,626 % | 0,245624 |
| Préfixe retardé | 55,631 % | 0,245592 |
| Coupe fixe 1 h | 55,598 % | 0,245599 |
| Coupe fixe 2 h | 55,636 % | 0,245626 |
| Marges seules | 55,645 % | 0,245658 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,088 point, IC mensuel 95 % [−0,230 ; +0,048] ; aucun avantage établi sur les témoins. Cette règle précise ne valide pas le choix de résolution à partir des tokens antérieurs ; elle n'écarte pas d'autres règles. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/octaveswitch_h1.py), [métriques](metrics.json). Fixtures : alternance et tendance à suffixe identique, sélection inchangée quand ce suffixe varie, causalité horaire. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ou prévision individuelle publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.octaveswitch_h1 exotic513/a
```
