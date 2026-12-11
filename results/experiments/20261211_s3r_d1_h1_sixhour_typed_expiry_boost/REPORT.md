# D1-1209 · Le petit boosting mérite un audit, pas une promotion

Sur les **1 826 jours**, résultat primaire 96 stades TRAIN long **52,962 %**, TWIN **54,521 %**, Ridge **52,885 %**. Delta primaire **−1,559 point**, IC95 % apparié mensuel **[−3,590 ; +0,598]**. Le bras secondaire à 32 stades atteint **55,292 %**, soit **+0,772 point** (IC95 % mensuel descriptif **[−0,559 ; +2,112]**, obtenu par relecture de cette sortie, pas par sélection). TRAIN court à 32 stades : **54,122 %**. Le résultat confirme qu’ajouter des stades peut dégrader ce signal, pas que le bras court en complexité se généralise.

Prochaine vérification : figer le bras 32 tel quel et disculper dépendance à la tranche d’entraînement ou à quelques blocs. Aucun choix sur la réserve. Précontrôle UTC et 72 rendements jusqu'à t−2d ; mêmes fixtures et grammaire que D1-1207. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_typed_expiry_boost_d1_1209.py SORTIE`.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).