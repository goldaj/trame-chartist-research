# D1-612 KERNELCHOIR — plus de filtres déplacent plus de décisions, sans gain

[Protocole](PROTOCOL.md) gelé avant l'essai (2d491dc87e20822777ba949e2230269d9b2bc7d8). Une banque fixe de filtres à trois positions lit les deux canaux corps/mèche à des écarts de 1, 2 ou 4 heures. Chaque filtre stocke la part de réponses positives et le maximum. On compare des préfixes de 8, 32 et 128 filtres, même cohorte, délai et décodeur, et une lecture permutée à 32 filtres qui conserve les couples mais détruit leur ordre. Les 16 H1 sont closes et gardées deux heures avant l’origine. Aucun apprentissage des noyaux ; seul le Ridge résiduel est ajusté.

| Variante | Champs (hors TWIN) | Précision équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|---:|
| base | 0 | 54,521 % | 0,247736 | 0 / 0 |
| cross | 72 | 52,835 % | 0,248527 | 202 / 228 |
| frugal | 24 | 53,029 % | 0,247981 | 123 / 147 |
| margins | 8 | 53,597 % | 0,247772 | 71 / 87 |
| permute | 72 | 51,123 % | 0,248472 | 162 / 221 |
| wide | 264 | 51,547 % | 0,251318 | 266 / 316 |

**Pas de gain.** Avec 8, 32, 128 filtres : 53,029 %, 52,835 %, 51,547 %, tous sous les marges et TWIN. La version large corrige davantage de décisions que la frugale (266 vs 123) mais dégrade plus (316 vs 147). Le candidat 32 filtres fait −1,686 point contre TWIN, IC 95 % apparié mensuel [−4,210 ; +0,696] points. La permutation modifie les champs dans les 1 826 fenêtres et 493 décisions diffèrent du candidat, mais son score inférieur ne suffit pas à attribuer un gain à l’ordre. 1 706 jours ajustables, repli TWIN ailleurs. Ça ne permet pas de trancher sur des convolutions apprises ou un entraînement plus long à représentation fixée.

Collision synthétique à inventaire égal, test de dilatation et mutation future. Ridge résiduel mensuel, 20 jours d'embargo et 90 apprentissages minimum, [empreintes et métriques](metrics.json), deux replays privés exacts en 1,88 s ensemble à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/kernelchoir_d1.py daily612/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
