# D1-443 THREEJUDGES

Trois critères peuvent donner des préférences collectives cycliques entre blocs, mais la configuration réelle n'en produit que 1 sur 1 706 fenêtres ajustables (0,06 %). Décaler les votes du troisième juge en produit 183 (10,73 %). Le témoin préserve les fréquences marginales mais pas la dépendance entre juges. La fixture confirme que le code détecte un cycle et reste nul en présence d'un classement transitif.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Cycles réels | 54,495 % | 0,247662 |
| Marges seules | 54,495 % | 0,247662 |
| Cycles avec troisième juge décalé | 54,614 % | 0,247663 |
| Duels sans cycles | 53,436 % | 0,247784 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, écart −0,025 point, IC95 apparié par mois [−1,255 ; +1,183]. Réel−marges a exactement zéro écart directionnel ; l'écart de Brier n'est que de 5,1e−10. Le gain contre le témoin par paires vient d'une moins bonne performance de ce témoin, pas du cycle. Les juges choisis sont trop redondants pour fournir des cycles fréquents. Il faut des juges mesurant des phénomènes distincts, pas plus de variantes du même corps.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/threejudges_d1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli TWIN conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/threejudges_d1.py daily443/a` ; répéter avec `daily443/b` et comparer les fichiers.
