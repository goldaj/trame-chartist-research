# H1-788 · PROTODENSITY

Deux passes de médoïdes sur les fenêtres passées réduisent à peine l'erreur de représentation. À 32 prototypes, la distance moyenne du mois suivant passe de **45,457 % à 45,448 %** ; les mots espacés restent meilleurs (**44,297 %**). À huit, elle passe de **50,406 % à 50,401 %**, contre **50,027 %** espacés. Tous les centres sont occupés hors apprentissage. Aucune conclusion sur une optimisation plus longue ou un autre point de départ.

| Variante | 8 prototypes | 32 prototypes |
|---|---:|---:|
| Médoïdes après deux passes | 55,589 % | 55,569 % |
| Prototypes initiaux | 55,589 % | 55,566 % |
| Mots espacés dans le passé | 55,633 % | 55,632 % |

**Zéro décision changée** par les médoïdes à huit et **une** à trente-deux par rapport à l'initialisation au même budget. CUT **55,714 %** ; écart du bras 32 −0,146 point (IC mensuel [−0,317 ; +0,026]). Son Brier 0,245613 est quasi identique au départ. Cet essai ne valide ni une représentation plus utile ni une meilleure prévision ; éviter de retoucher la même initialisation sans raison.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/protodensity_h1.py) · [Métriques et empreintes](metrics.json). 43 800 origines, reproductions exactes des directions de H1-787 pour le témoin. Exécuter d'abord [H1-787](../20261209_s3r_exotic_protospread/REPORT.md), puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.protodensity_h1 exotic788/a`, puis `b`. Deux lectures exactes (2,45 et 2,19 s), réserve fermée.
