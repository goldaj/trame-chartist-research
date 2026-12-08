# D1-437 NEWSUPPORT
Élargir de dix à vingt-et-un candidats et choisir les bascules sans quota forcé. [Protocole](PROTOCOL.md) gelé avant calcul (`02f781e`), même cible et seuil TWIN, 1 826 origines. Aucun doublon binaire. Les nouveaux modèles ajoutent **382 jours** de désaccords, dont 328 après le démarrage commun des plis. Dans ce dernier lot, 155 seraient réparables avec la réponse. Le plafond rétrospectif des désaccords ajustables monte de **69,463 % à 77,938 %**. Ce potentiel ne prédit rien.

| Routeur | Bascules | Corrections / dégradations | Exactitude équilibrée | Brier |
|---|---:|---:|---:|---:|
| Pool élargi et contraste de courbe | 305 | 132 / 173 | 53,550 % | 0,247749 |
| Même règle, nouveaux désaccords interdits | 204 | 86 / 118 | 53,619 % | 0,247856 |
| Pool élargi sans contraste | 331 | 146 / 185 | 53,770 % | 0,247680 |
| Ancien pool et contraste | 193 | 81 / 112 | 53,628 % | 0,247768 |
| TWIN | 0 | — | 54,521 % | 0,247736 |

Dans les désaccords exclusivement nouveaux, le candidat bascule 101 fois, corrige 46 et dégrade 55. Toutes ses 305 bascules vont de hausse vers non-hausse, ce qui signale un routeur unilatéral sur ce lot, pas une règle universelle de marché. Écart face à TWIN −0,970 point (IC mensuel 95 % [−2,798 ; +0,868]). La couverture supplémentaire est vérifiée ; aucun avantage de direction pour le choix causal. Le besoin est de distinguer de vrais motifs associés aux corrections, pas de multiplier les désaccords sans pouvoir les trier.

[Code](../../../research/token_grammar/newsupport_d1.py) et [métriques](metrics.json), deux exécutions CPU identiques octet pour octet. Fixtures de coût de classe, étiquettes hors TRAIN et complémentarité. Aucun prix, prévision par origine, accès réserve ou ordre.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.newsupport_d1 daily437/a
```
