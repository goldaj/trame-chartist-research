# D1 · Le filtre apprenant corrige moins que la chaîne seule

Protocole préalable cca3649107b15b1156441b6f7ce81f06486fc47d. Trois fixtures UTC vérifiées. 174 dates appariées S1 2020 pour les briques IID. 84 désaccords en S2 2020 pour le sélecteur, dont 39 où la chaîne a raison. Sélection sans cadence imposée. Sur 364 dates de 2021 avant réserve, 138 désaccords potentiels.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs | Quantiles 5–95 % du delta vs TWIN |
|---|---:|---:|---:|
| TWIN | 55,838 % | — | — |
| Chaîne active sans filtrage | 57,512 % | 72 / 66 | [−1,776 ; +5,317] |
| Témoin faible marge TWIN | 56,095 % | 33 / 32 | [−2,486 ; +2,924] |
| Filtre appris sur S2 2020 | 56,400 % | 7 / 5 | [−1,174 ; +2,567] |

Le filtre change 12 décisions sur 138 possibles sans créer de gain fiable. Il conserve deux corrections nettes contre six pour la chaîne seule : moins d'erreurs introduites, mais aussi moins de bonnes corrections. Le modèle non filtré est proche du score du test antérieur entraîné sur tout 2020 (57,439 %), mais c’est le même calendrier d’évaluation, pas deux validations indépendantes. La dernière origine dont la cible tombe en 2022 est exclue ; réserve fermée.
