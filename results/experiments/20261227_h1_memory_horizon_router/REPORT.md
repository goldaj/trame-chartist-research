# H+1 · Routeur de profondeur de mémoire : résultats

[Protocole avant calcul](PROTOCOL.md). 8756 TRAIN 2018, 2920 DEV 2019, huit bras. 16 fichiers natifs vérifiés ; aucune réserve 2022–26. Fixtures PASS, deux exécutions identiques.

| Bras | BA | Accuracy | Brier | Δ FULL pp | Borne 5% pp | Réparations / dégradations vs FULL |
|---|---:|---:|---:|---:|---:|---:|
| FIT | 56.018 % | 55.993 % | 0.24645 | 0.000 | 0.000 | 0 / 0 |
| FULL | 56.018 % | 55.993 % | 0.24646 | 0.000 | 0.000 | 0 / 0 |
| W72 | 52.369 % | 52.295 % | 0.26322 | -3.648 | -5.387 | 468 / 576 |
| W336 | 54.199 % | 54.212 % | 0.25157 | -1.818 | -3.216 | 334 / 386 |
| W1440 | 55.628 % | 55.685 % | 0.24742 | -0.389 | -0.916 | 53 / 62 |
| MIX | 54.679 % | 54.726 % | 0.24856 | -1.339 | -2.408 | 200 / 237 |
| ROUTER | 54.665 % | 54.692 % | 0.24769 | -1.353 | -2.223 | 80 / 118 |
| LAG | 54.873 % | 54.897 % | 0.24762 | -1.144 | -1.886 | 77 / 109 |

**Conclusion** : FIT et FULL 56,018 %, W1440 55,628 %, W336 54,199 %, W72 52,369 %. ROUTER 54,665 %, MIX 54,679 %, LAG 54,873 % : adaptation rapide aux pertes passées ne bat ni mélange simple ni mémoire complète. Expert FULL dominant 2024/2920 origines (69,3 %), W72 21, W336 278, W1440 597 ; le mécanisme détecte surtout le bénéfice de mémoire longue sans réussir à le préserver. FULL et FIT affichent même BA, vérifier les changements exacts dans les agrégats. La fenêtre compte des observations admissibles, pas des heures civiles en présence de trous ; l'expérience ne prouve pas qu'une mémoire courte est toujours nuisible. Aucun CUT apparié, aucune promotion, aucun retune.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `18f9c5afbe6e17c181cc0104db8825d33fa7854e9bcbb727016c4c04b305aff2`. Aucun prix brut, poids ou résultat individuel publié.
