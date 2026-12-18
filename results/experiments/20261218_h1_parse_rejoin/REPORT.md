# TRAME H+1 : deux lectures des minutes et retour à l’accord

**Pas de promotion.** BTC/USD Bitstamp, même cible et mêmes 17 520 heures 2020/21 que CUT. Les bougies minute sont traitées comme ouvertes à leur horodatage : dernière ligne une minute avant l’origine. La reconstruction du signe de la clôture concorde avec le label gelé sur 100 % du lot. Entraînement 2017–2019, 26 277 lignes (3 exclues faute de recul minute). Aucun accès à la réserve 2022–2026.

| Variante | 2020 | 2021 | Pool | Écart vs CUT |
|---|---:|---:|---:|---:|
| CUT gelé | 56,83 % | 53,81 % | **55,31 %** | 0 |
| Résumé statique des deux lectures | 54,08 % | 51,93 % | 53,00 % | −2,31 pts |
| Statique + épisodes réels de retour à l’accord | 54,22 % | 52,30 % | 53,25 % | −2,06 pts |
| Statique + décalage placebo d’une lecture | 54,05 % | 51,28 % | 52,64 % | −2,66 pts |

Face au même modèle statique, les épisodes réels corrigent **332** erreurs et en introduisent **290** (622 bascules), soit +0,249 point, intervalle bootstrap par jours à 95 % **[−0,031 ; +0,526] point**. Face à CUT : 1 977 corrections et 2 295 erreurs introduites, intervalle **[−2,709 ; −1,420] points**. Comme la dynamique n'est pas ajoutée à CUT ici, ce test n'établit pas si elle pourrait fournir un petit signal marginal à CUT. Le placebo conserve les marges de chaque lecture dans l’heure, pas exactement le nombre de désaccords conjoints (limite annoncée). Au moins un retour observé survient dans 99,89 % des origines ; son existence seule n'offre pas un bon filtre.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Exécution dot cloud, un processus CPU : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine-des-années-minute> <banque-CUT-gelée>`. Aucune série privée ni prédiction individuelle publiée. Résultats exploratoires, pas une validation des 60 %.
