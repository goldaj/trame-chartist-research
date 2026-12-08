# H1-511 PHASEWEAVE
Deux voix au même temps virtuel : signe du corps, et ce signe muni d'un accent si une mèche nette domine. On superpose des retours de cadence 3 et 5 heures, sans chercher la phase favorable. [Protocole](PROTOCOL.md) gelé avant calcul (`62d132b`), garde d'une heure, 43 800 origines, 43 056 ajustables. Les accents non nuls représentent 35,72 % des lettres ; le déphasage change 42 852 mots (99,53 %). Les produits font changer 180 décisions par rapport à la version additive, mais pas de gain directionnel.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Deux cadences avec produits | 55,645 % | 0,245554 |
| Deux cadences sans produits | 55,646 % | 0,245555 |
| Phases décalées | 55,604 % | 0,245560 |
| Marges seules | 55,616 % | 0,245572 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,070 point, IC mensuel 95 % [−0,230 ; +0,076]. Brier descriptivement meilleur sans avantage de direction ; tous les contrastes directionnels recoupent zéro. Les deux cadences partagent une observation par fenêtre, donc leurs moyennes ne sont pas strictement indépendantes. Objectif 60 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/phaseweave_h1.py), [métriques](metrics.json). Fixtures : marges fixes et phase changeante, support et intersection, causalité. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ou prévision individuelle publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.phaseweave_h1 exotic511/a
```
