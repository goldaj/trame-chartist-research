# Contrôle de dérive J+1 par échange de blocs

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/5b9be759bbb27ed98e3a27924f8753e57be3d360/research/glass_ceiling/20261227_d1_drift_block_exchange/PROTOCOL.md). 3 fits reproduits TRAIN avant 2015, 12 diagnostics sur quatre fenêtres tronquées en blocs complets de 30 jours, 4 contrastes ×1000 permutations. 3055 ms, fixtures PASS et identités vérifiées. 2015/2020–21 12/24 blocs (5/11 jours finals retirés), 2017/2019 12/12 blocs (5/5 retirés). Les permutations ne rechoisissent ni décodeur ni partition.

| Contraste | Périodes | Association pp | p95 abs pp | p empirique | Composition pp | p95 abs pp | Variation gain pp | p95 abs pp |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BAG vs LAST | 2015→2020 | -3.012 | 8.441 | 0.509 | -0.982 | 1.333 | -3.995 | 8.029 |
| WORD vs LAST | 2015→2020 | 9.891 | 11.446 | 0.098 | -2.208 | 3.840 | 7.133 | 11.833 |
| BAG vs LAST | 2017→2019 | 10.789 | 9.440 | 0.024 | -0.438 | 2.043 | 10.004 | 9.914 |
| WORD vs LAST | 2017→2019 | 5.354 | 8.556 | 0.253 | -0.823 | 3.326 | 9.396 | 9.684 |

## Interprétation

- Les trois autres termes d'association n'excèdent pas p95. Seul BAG2017→2019 association +10,789 pp excède p95 9,440 pp, p empirique 0,024 ; variation gain +10,004 pp, p95 9,914, p=0,048. Ce cas ne suffit pas à établir une dérive reproductible. Même une correction Bonferroni conservatrice sur les quatre contrastes d'association prévus demanderait p≤0,0125 ; aucun ne passe. Les autres composantes sont également descriptives.
- BAG2015→2020/21 association −3,012 pp est bien en deçà de p95 8,441. WORD2015→2020/21 association +9,891, p95 11,446. L'importance algébrique des termes d'association dans la décomposition n'est donc pas une preuve de dérive systématique au-delà de variabilité d'échantillonnage.
- Le témoin préserve l'ordre interne aux blocs mais juxtapose des blocs issus d'époques différentes; la nulle d'échangeabilité des blocs ne peut être assurée pour un marché, et le découpage 30 jours est fixé. Pseudo-périodes ne représentent pas de vraies prévisions en ligne ; le modèle est fixe TRAIN d'avant les quatre fenêtres. Le test ne prouve ni stationnarité ni absence d'effet. P-values ne sont pas un contrôle universel de multiplicité au long de la campagne.
- Aucun gain confirmé, aucune promotion. Prochaine recherche : obtenir une mesure conditionnelle sur des blocs suffisamment soutenus, puis tester un changement causal, sans retuner ces périodes. Données historiques personnelles, réserve 2022–26 fermée.
