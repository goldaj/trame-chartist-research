# D1-1186 · Repères Nyström à représentation quotidienne fixe

| Repères Nyström | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|
| 64 | 50,876 % | 51,308 % |
| 256 | 50,808 % | **51,037 %** |

Le modèle principal perd −3,484 points contre **TWIN 54,521 %** (IC95 % par mois [−5,280 ; −1,675], avant correction globale d’exploration), sous le linéaire complet **52,538 %**. Durée seule 51,105 %, agrégat plus grossier 51,885 % avec 256 repères et TRAIN long. Plus d’historique améliore chacune des tailles, mais agrandir l’approximation n’apporte pas de gain dans cette grille quotidienne. Pas de généralisation à tous les noyaux.

1 436 origines TRAIN long, 1 826 jours communs, 492 fermetures. Caractéristiques H1 sur blocs quotidiens UTC, pas de M1 dans ce port. Contrôle UTC et deux sorties identiques (3,62 et 3,19 s murales mono-fil). `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/h1_nystrom_landmarks_d1_1186.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/h1_nystrom_landmarks_d1_1186.py). Pas de nouvelle grammaire ni accès à la réserve.
