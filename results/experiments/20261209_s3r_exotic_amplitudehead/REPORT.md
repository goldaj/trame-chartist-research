# H1-800 AMPLITUDEHEAD · Deux décisions séparent le réel du leurre

**55,678 %** pour le modèle entraîné à prévoir ensemble direction et amplitude, contre **55,715 %** pour le même modèle binaire et **55,714 %** pour CUT. Le vrai label d'amplitude ajoute seulement **deux directions différentes sur 43 800 (0,0046 %)** par rapport au même label décalé à l'entraînement. Le test ne démontre aucun apport à la cible.

| Apprentissage | H+1 | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Sens seul | 55,715 % | 0,245625 | 71 / 71 |
| Sens × amplitude réelle | 55,678 % | 0,245633 | 28 / 44 |
| Sens × amplitude décalée de 47 heures éligibles | 55,674 % | 0,245633 | 27 / 45 |

**48,44 %** des heures cibles dépassent la médiane des 16 amplitudes connues du token d'entrée. Ce label auxiliaire n'est utilisé que dans les heures du TRAIN. À la prévision, les deux probabilités haussières sont sommées, sans accéder à l'amplitude future. Le vrai auxiliaire modifie 70 directions par rapport au binaire ; le changement ressemble surtout à un effet du paramétrage quatre classes, pas à l'ordre exact des labels d'amplitude. Face au binaire : −0,037 point, IC95 % mensuel −0,073 à −0,002 sur le lot exploratoire. Les rappels diminuent sur les deux sens face à CUT.

Bitstamp BTC/USD, 16 bougies closes finissant deux heures avant l'origine, 43 056 ajustements et 744 replis CUT, mois/embargo 20 h. Cohérence entre étiquette directionnelle et clôtures vérifiée, tests de marginalisation et préfixe. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ni résultat par cas publié. Réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/amplitudehead_h1_800.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/amplitudehead_h1_800.py exotic800/a`.
