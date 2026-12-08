# H1-563 STRETCHGAP

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/stretchgap_h1.py). Le cache 2021 [D1-478](../20261208_s3r_d1_triplequote/REPORT.md) distingue mark, indice et spot. Ici le token mesure si les deux écarts **s'élargissent ou se réduisent ensemble**, pas leur niveau relatif. Les 36 empreintes, les heures communes et l'empreinte du validateur sont conservées. La rotation préserve les fréquences et modifie les appariements ; une insertion après la coupure ne change pas la lecture. Le garde de deux heures ne prouve pas une disponibilité historique en direct.

8 549 origines avec une suite de huit heures complète, 7 153 ajustables, toutes en 2021 après amorçage. La rotation modifie 4 449 mots et 51 décisions, les marges seules 17 décisions. Précision équilibrée sur les mêmes 7 153 heures : **53,859 %**, rotation 53,816 %, marges 53,873 %, CUT **54,025 %**. Delta sur CUT −0,166 point, IC95 % par mois [−0,443 ; +0,156]. Sur les 43 800 origines, **55,688 % contre 55,714 % CUT**. Brier sur le support 0,248197 contre 0,248050. Aucun gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.stretchgap_h1 exotic563/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
