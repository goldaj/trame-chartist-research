# Méta D1 · Quatre lectures et stratégie de fusion préquentielle
27 décembre 2026. **Résultat négatif face à la référence historique, haut plafond rétrospectif non exploitable.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/affef81152146d81373bfea9801130e2ac613b08/results/experiments/20261227_meta_d1_crossfit_stack/PROTOCOL.md) ; [runner](run.mjs) ; [métriques](metrics.json).

Source blob a8f2da91cb00fce75117ba5bf000384f240abd56, mêmes données pré-2022 (empreinte FNV-1a 64 8bc16902c74ab2e0). 2127 TRAIN experts (2012–17), 730 VALID méta (2018–19), 731 MONITOR (2020–21), 333 non-hausses et 398 hausses. Deux exécutions identiques ; fixture temporelle renforcée (deux résultats futurs hypothétiques donnent même prévision puis états distincts) et troisième exécution identique. V8 hébergé ; wrapper Node non exécuté séparément. Pas de prix/poids/prédictions individuelles publiés.

| Bras | BA MONITOR % | 2020 % | 2021 % | Δ moyenne pts | Borne basse pts | Réparations | Dégradations |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 47.535 | 47.721 | 46.767 | 2.638 | 0.262 | 70 | 41 |
| B | 48.706 | 48.692 | 48.826 | 3.810 | 0.099 | 158 | 147 |
| C | 46.196 | 44.701 | 47.303 | 1.300 | -2.138 | 103 | 103 |
| D | 53.026 | 51.682 | 53.845 | 8.129 | 4.949 | 202 | 141 |
| MEAN | 44.897 | 42.686 | 46.502 | 0.000 | 0.000 | 0 | 0 |
| VALID_BEST_D | 53.026 | 51.682 | 53.845 | 8.129 | 4.949 | 202 | 141 |
| STACK | 47.535 | 47.721 | 46.767 | 2.638 | 0.262 | 70 | 41 |
| ONLINE | 49.519 | 49.354 | 50.000 | 4.622 | 1.988 | 234 | 165 |

**Oracle après connaissance des réponses : 92.940 % BA**, 675/731 bonnes directions possibles parmi quatre experts ; pas un prédicteur et pas un objectif atteint. Le meilleur expert D (volume + signe) sélectionné sur VALID fait 53,026 %, contre 44,897 % pour moyenne uniforme. Le stack 47,535 % et apprentissage après chaque clôture 49,519 % ne dépassent pas D. Le contraste positif de l'online par rapport à la moyenne n'est qu'un gain face à un mauvais témoin ; aucun 60 % confirmé. La comparaison TWIN 56,317% est seulement descriptive puisque le vecteur exact est indisponible.

Conclusion : malgré la complémentarité rétrospective, l'apprentissage de fusion n'identifie pas le bon expert à l'origine. Ne pas retuner les poids de ce pool sur MONITOR. Prochain mécanisme : introduire des experts réellement différents ou une mesure indépendante de la détectabilité des erreurs, et comparer avec un témoin fort local. Aucune réserve 2022–26 ni ordre. Reproduction `node run.mjs pre2022.csv` (extraction exclusive lignes 1–3654 LF final).
