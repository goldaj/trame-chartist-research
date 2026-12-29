# Rotation d'experts à partir des réponses déjà connues — BTC, ETH, XRP, LTC (J+1)

**Aucun passage en production.** 216 évaluations (27 bras × 8 fenêtres), deux exécutions identiques (SHA du JSON complet 25f745cec92b78de987c967f3b856e074380139ab0479343b456d68d9da8c3a1), 16 empreintes d'archives vérifiées, 188 contrôles de préfixe et 48 invariances par changement d'étiquette future. 160 origines d'apprentissage et 184 d'initialisation par actif, sous réserve du support exact indiqué dans les métriques. Les huit experts propres et le neuvième intégrant trois autres actifs sont figés, seules leurs performances observées jusqu'à la dernière bougie close évoluent. Pas de calcul 2022–2026.

| Actif / fenêtre | LAST | COUNT8 | PEER | STATIC propre | Meilleur adaptatif propre* | Meilleur adaptatif +pairs* |
|---|---:|---:|---:|---:|---|---|
| BTC 2019–2019 | 51.005% | 47.367% | 51.005% | 51.005% | SOFT30-OWN 53.100% | SOFT30-PEER 52.850% |
| BTC 2020–2021 | 57.362% | 55.636% | 57.362% | 57.362% | SOFT365-OWN 57.212% | SOFT365-PEER 57.362% |
| ETH 2019–2019 | 56.510% | 51.904% | 52.652% | 51.807% | SOFT365-OWN 56.167% | SOFT30-PEER 55.070% |
| ETH 2020–2021 | 55.271% | 51.169% | 57.356% | 55.300% | SOFT365-OWN 55.478% | HARD365-PEER 56.639% |
| XRP 2019–2019 | 58.100% | 53.899% | 56.267% | 58.356% | SOFT365-OWN 58.650% | SOFT90-PEER 58.318% |
| XRP 2020–2021 | 56.684% | 51.982% | 55.998% | 56.234% | SOFT90-OWN 56.524% | SOFT30-PEER 56.342% |
| LTC 2019–2019 | 53.709% | 54.032% | 53.311% | 56.697% | HARD365-OWN 55.886% | SOFT30-PEER 55.586% |
| LTC 2020–2021 | 53.245% | 55.104% | 54.096% | 52.013% | SOFT365-OWN 53.079% | SOFT365-PEER 54.130% |

*Maximum descriptif calculé après coup, jamais sélectionné comme modèle. Tous les bras sont conservés dans metrics.json.

- BTC 2020–21 : SOFT365-PEER reproduit précisément LAST (0 changement, 57,362 %). SOFT30-OWN 57,193 % (15 réparations, 14 dommages, borne −1,274 pp contre LAST), HARD30-PEER 56,307 % (79/79). Le pair ne résout pas la sélection.
- LTC 2020–21 : SOFT365-PEER 54,130 % contre LAST 53,245 % (10 réparations, 4 dommages, borne +0,055 pp), mais COUNT8 55,104 % (borne −2,859 pp) et PEER seul 54,096 % (borne −1,539 pp). Ce résultat n'est donc pas une amélioration robuste.
- ETH 2020–21 : HARD365-PEER 56,639 % mais inférieur au simple PEERCOUNT 57,356 %. XRP 2019 SOFT365-OWN 58,650 % contre LAST 58,100 %, borne nulle, et le maximum pair demeure inférieur à l'expert propre.
- Aucun des 12 routeurs adaptatifs dans aucune des 8 fenêtres ne présente une borne strictement positive contre les trois témoins LAST/COUNT/PEER. Les résultats d'une recherche de max ne sont pas un test hors échantillon indépendant. La rotation seule ne suffit pas à transformer la complémentarité rétrospective en signal causal.

[Préenregistrement](PREREGISTRATION.md) · [Code](run.py) · [Métriques agrégées](metrics.json). Les paires oracle déjà publiées dans le lot précédent ont été omises du JSON publié ici, sans modifier la comparaison ni la vérification des deux sorties complètes. Aucune archive brute ni prédiction individuelle n'est redistribuée.
