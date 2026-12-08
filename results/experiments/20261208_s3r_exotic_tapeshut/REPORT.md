# H1-512 TAPESHUT
Une impulsion isolée peut-elle masquer le mouvement de fond ? Deux fenêtres de cinq pas minute, dernière bougie fermée deux minutes avant l'origine. [Protocole](PROTOCOL.md) gelé avant calcul (`4a60100`). 43 800 origines, 43 056 ajustables. Dans 19 013 fenêtres (44,16 %), retirer le pas le plus grand change la catégorie du signe net, neutre compris. Aucun changement de cible ou de prix de départ. Le modèle CUT complet reste identique entre les bras : le retrait vise uniquement le canal additionnel, donc ne teste pas la dépendance de CUT lui-même à ce pas.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Retrait du plus grand pas | 55,566 % | 0,245573 |
| Retrait du troisième pas | 55,610 % | 0,245572 |
| Retrait du plus grand, sur bloc antérieur | 55,640 % | 0,245583 |
| Marges seules | 55,642 % | 0,245575 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,148 point (IC mensuel apparié 95 % [−0,296 ; −0,003]). Les contrastes entre retraits et marges recoupent zéro. Brier descriptivement meilleur que CUT, aucun gain directionnel. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/tapeshut_h1.py), [métriques et empreintes](metrics.json). Fixtures : influence de l'impulsion, témoin fixe, zéro et causalité minute. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ou prévision individuelle publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.tapeshut_h1 exotic512/a
```
