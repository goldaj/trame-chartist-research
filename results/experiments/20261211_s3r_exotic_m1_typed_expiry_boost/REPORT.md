# H1-1310 · Plus de stades n’améliorent pas le même token

Sur **43 800 origines** : boosting 96 stades TRAIN long **55,625 %**, 32 stades **55,694 %**, modèle linéaire **55,674 %**, CUT **55,714 %**. Delta primaire **−0,089 point**, IC95 % mensuel **[−0,219 ; +0,045]**, 763 décisions différentes. Les 96 stades en TRAIN court atteignent **55,584 %** : étendre l’historique aide ce bras en brut, sans le faire dépasser CUT. La durée seule et l’histogramme au même budget sont également sous CUT.

Même token d’expiration par identité que H1-1308, pas une grammaire de plus. Fixtures et sources inchangées ; deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_typed_expiry_boost_h1_1310.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).