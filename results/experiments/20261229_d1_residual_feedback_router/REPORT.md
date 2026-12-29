# Routeur journalier sur les erreurs passées du décodeur

[Protocole](PROTOCOL.md) préenregistré à `cb0c24aed3973b72cc8c805914751cfbab74cb99`. Empreinte du CSV 2012–2021 conforme ; 1 024 états synthétiques, deux exécutions identiques. Pour chaque fenêtre, le décodeur est ajusté avant l'année de calibration, puis le routeur reçoit uniquement les erreurs du décodeur gelé pendant cette année. Les neuf premiers exemples de calibration servent d'amorçage, contrairement à H1 qui dispose d'une mémoire déjà amorcée à sa frontière. Les erreurs sont calculées après la vérité, sans refaire la prédiction précédente. 42 évaluations sur six fenêtres ; mêmes origines pour les sept bras. 

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne Δ vs COUNT8 2020/21 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 46.932 | 46.597 | 55.632 | 51.005 | 57.362 | 1.056 |
| COUNT8 | 55.274 | 54.954 | 49.180 | 51.347 | 50.239 | 52.992 | 0.000 |
| STATIC | 50.000 | 54.954 | 50.000 | 50.000 | 50.239 | 50.000 | -5.618 |
| ERR1 | 50.000 | 53.251 | 48.722 | 50.000 | 50.822 | 49.294 | -7.428 |
| ERR8 | 51.847 | 54.212 | 48.353 | 51.313 | 50.906 | 48.475 | -8.037 |
| STREAK | 49.835 | 53.251 | 51.381 | 49.552 | 52.651 | 51.357 | -4.597 |
| DELAY | 54.623 | 54.469 | 51.056 | 54.502 | 48.562 | 47.740 | -8.687 |

BA en %. 2015 et 2016 : COUNT8 supérieur à LAST sans apport de la mémoire, malgré des résultats locaux de DELAY contre LAST. 2017 STREAK 51,381 % contre LAST46,597, mais son IC contre COUNT8 ou STATIC traverse zéro. En 2018 DELAY 54,502 % vs STATIC50,000 (borne +2,301 pp) mais inférieur à LAST55,632 et borne vs COUNT8 −0,123 pp. 2019 STREAK 52,651 % reste non robuste. 

2020–21 : LAST57,362 %, COUNT8 52,992 %. La calibration de STATIC (score de classe non pondéré) choisit une prédiction constante, BA50,000 : distinguer équilibre de classes et exactitude brute. ERR8 48,475 % (173R/199H) et DELAY47,740 % (170R/204H) vs COUNT8, STREAK51,357 %. Aucun bras d'erreurs n'améliore COUNT8 avec borne positive dans aucune des six fenêtres ; pas de transport. Les erreurs ne sont pas un nouveau flux exogène. Ces résultats ne réfutent pas tous les apprentissages en ligne : ils écartent ce mécanisme de correction spécifique, sans promotion et sans ouvrir la réserve. Référence TWIN non appariée.

[Code](runner.js) · [Métriques](METRICS.json).
