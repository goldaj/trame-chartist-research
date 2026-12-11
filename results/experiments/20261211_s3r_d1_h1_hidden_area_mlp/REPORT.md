# D1-1178 · Taille et durée du MLP à J+1

| Largeur | 8 passes | 32 passes |
|---|---:|---:|
| 8 | 49,779 % | 49,394 % |
| 32 | 52,326 % | **51,877 %** |

Le grand/long est sous **TWIN 54,521 %**, −2,644 points (IC95 % par mois [−4,664 ; −0,693], avant correction globale d’exploration). Le linéaire complet obtient 52,538 %, le MLP grand/long à durée seule 52,367 %. Agrandir aide dans ce test, prolonger nuit aux deux tailles en quotidien. Contrairement à H+1 où le test de la durée est positif, ni les conditions d’apprentissage ni le nombre de points ne sont identiques entre horizons : ne pas généraliser à tous les modèles.

1 436 TRAIN, 1 826 jours communs, 492 fermetures. Caractéristiques H1 sur blocs quotidiens UTC, pas de données M1 pour ce port. Contrôle UTC passé et deux sorties identiques (4,46 s, 3,97 s murales, un fil, scikit-learn 1.8.0). `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/h1_hidden_area_mlp_d1_1178.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/h1_hidden_area_mlp_d1_1178.py). Aucun changement de grammaire canonique ni accès à la réserve.
