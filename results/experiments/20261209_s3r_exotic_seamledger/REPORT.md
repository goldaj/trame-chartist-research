# H1-843 · SEAMLEDGER

**La bascule entre écarts d’ouverture et corps ne bat pas CUT.** Deux cumuls tiennent séparément l’écart entre l’ouverture et la clôture précédente, et le mouvement entre ouverture et clôture. Ils reconstituent le mouvement réel clôture-à-clôture sur chaque préfixe. Fermer lorsque le cumul des écarts change de signe mais que celui des corps et le mouvement total gardent leur signe. Le contrôle n’assimile pas un cumul nul à un changement de signe ; la fixture distingue la bascule partielle de l’inversion totale, et le suffixe ne modifie pas la coupe.

Sur **43 795 heures appariées**, 2017–21 : **25 268** fermetures à la minute (57,69 %, médiane 7 min), contre **11 806** à 5 min (26,96 %, médiane 20 min). À 5 min, les écarts internes aux cinq minutes sont absorbés par le corps : la comparaison n’isole pas le seul nombre de bougies. TRAIN 17 416 origines courtes et 34 619 longues ; 8 113 ou 14 984 fermetures dans la variante principale.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Inversion des écarts M1 | 25268 | 55,705 % | 55,703 % |
| Inversion du corps M1 | 19354 | 55,696 % | 55,702 % |
| Inversion avec écarts décalés vers le passé | 25782 | 55,698 % | 55,701 % |
| Inversion des écarts 5 min | 11806 | 55,698 % | 55,689 % |

BA sur 43 800 origines, fenêtres invalides et fragments ouverts sur CUT. Principal : **330 décisions différentes**, **−0,011 point** (IC mensuel apparié [−0,093 ; +0,073]). Rien n’établit une amélioration ni une différence utile face au témoin décalé. L’écart d’ouverture déduit de OHLC n’apporte pas la preuve d’une transaction intervenue entre deux bougies. Réserve 2022–26 fermée, or non testé, aucun ordre, aucun prix ou résultat individuel publié.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/seamledger_h1_843.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/seamledger_h1_843.py <sortie>`.
