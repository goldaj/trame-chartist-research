# H1-420 GRAMMARPICK — un pool élargi est complémentaire, le routage reste à trouver

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/grammarpick_h1.py) · [Agrégats et empreintes](metrics.json) · [Volet D1](../20261207_s3r_d1_grammarrout/REPORT.md)

**41 sorties de candidats distinctes** plus CUT, alignées bit à bit sur le calendrier, le label, le seuil et la référence. Dans les 419 cycles précédents, 96 n'avaient pas d'archive au chemin retenu, 281 n'avaient pas les champs requis, une sortie avait les mêmes décisions qu'une autre. Un seul bras fixe `cross` par cycle ; ces nombres ne sont pas un recensement des grammaires uniques. L'alignement ne démontre ni chronologie des choix humains de modèles ni indépendance du pool.

Au moins une décision diffère de CUT sur **8 048** origines sur 43 800, et **3 913** erreurs pourraient être réparées avec vérité déjà connue. Borne de choix parfait **64,642 %** ; les **57,753 %** de [H1-398](../20261207_s3r_exotic_votelimit/REPORT.md) ne portaient que sur sept familles. Le plafond élargi dépasse donc 60 % à titre rétrospectif, pas le score d'un modèle.

| Bras sur toutes origines | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Sélecteur sans état | 55,783 % brut, non confirmé |
| État retardé | 55,697 % |
| Sélecteur par quatre situations | 55,695 % |

État réel moins CUT : −0,019 point (IC95 mensuel [−0,177 ; +0,122]), 576 réparations et 592 dégradations. Face au témoin désynchronisé : écart −0,001 point, nul à la précision pratique ; face au sélecteur sans état : −0,088 point (IC [−0,240 ; +0,058]). Les pertes de prévision, en bits/origine : 0,986964 pour le contexte contre 0,986882 sans contexte et 0,987349 CUT. Pas d'avantage établi des quatre situations. Un prochain routeur doit disposer d'information nouvelle sur le **désaccord** plutôt que multiplier les réglages parmi ces quatre classes.

43 056 origines ajustables, Bitstamp 2017–21, deux répétitions exactes ; 20 h embargo externe et interne, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207). Pas de réserve ni de sorties unitaires publiées. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/grammarpick_h1.py exotic420/a` avec archives alignées conservées séparément.
