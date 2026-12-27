# Direction : information conditionnelle plutôt que richesse du token

Diagnostic du lot effort/résultat J+1. **48 rejeux de parité identiques** (métriques, support, décisions changées) ; 42 diagnostics et 8 400 permutations conditionnelles. Pas de nouveau fit comptabilisé. [Protocole et démonstration de la borne](PROTOCOL.md), [code](run.js), [agrégats](metrics.json). Fixtures réussies. Réserve fermée.

La BA optimale sous loi rééquilibrée vérifie ΔBA ≤ sqrt(I*(Y;X|Z)/2), avec le dernier signe Z coarsening du token X. C'est une condition nécessaire de population ; sur les données TEST, une information et BA oracle estimées restent des diagnostics rétrospectifs. Elle ne s'applique pas en remplaçant la BA oracle coarse par une performance apprise sous-optimale. Le plafond empirique peut monter par fragmentation. Permuter les cellules fines **dans** le dernier signe préserve la relation coarse/label et l'occupation fine ; contrairement à un simple shuffle global, la capacité prédictive du coarse n'est pas détruite. Le placebo ne préserve pas l'autocorrélation temporelle et ses quantiles ne sont pas un test corrigé.

| Fenêtre | Bras | I empirique (nats) | p95 placebo | BA oracle fine | Δ NLL équilibrée (nats) | borne Δ NLL |
|---|---|---:|---:|---:|---:|---:|
| 2015 | A | 0.000413 | 0.010139 | 57.458 % | 0.000015 | -0.000380 |
| 2015 | V | 0.004025 | 0.015100 | 57.458 % | -0.002538 | -0.010096 |
| 2015 | R | 0.001906 | 0.007442 | 57.458 % | -0.002171 | -0.006071 |
| 2015 | S | 0.000057 | 0.009078 | 57.458 % | -0.000154 | -0.000656 |
| 2015 | AV | 0.010071 | 0.031104 | 57.683 % | -0.005089 | -0.017114 |
| 2015 | S-LAG | 0.000035 | 0.010732 | 57.458 % | -0.000922 | -0.005242 |
| 2015 | S-V | 0.005460 | 0.031742 | 57.465 % | -0.003970 | -0.013141 |
| 2016 | A | 0.007610 | 0.009131 | 55.998 % | -0.000202 | -0.000613 |
| 2016 | V | 0.014525 | 0.014939 | 55.852 % | -0.007463 | -0.018854 |
| 2016 | R | 0.011911 | 0.007915 | 57.399 % | 0.004945 | 0.001653 |
| 2016 | S | 0.005878 | 0.007916 | 55.641 % | 0.000156 | 0.000039 |
| 2016 | AV | 0.028316 | 0.027011 | 58.929 % | -0.005922 | -0.015794 |
| 2016 | S-LAG | 0.003361 | 0.008290 | 54.066 % | -0.002024 | -0.003845 |
| 2016 | S-V | 0.023603 | 0.027005 | 59.496 % | -0.008817 | -0.019484 |
| 2017 | A | 0.000098 | 0.007148 | 53.403 % | -0.000889 | -0.002420 |
| 2017 | V | 0.002002 | 0.014875 | 53.481 % | -0.004010 | -0.007856 |
| 2017 | R | 0.000327 | 0.007666 | 53.403 % | -0.003253 | -0.007435 |
| 2017 | S | 0.000103 | 0.007811 | 53.403 % | -0.000364 | -0.002144 |
| 2017 | AV | 0.002892 | 0.028314 | 53.940 % | -0.007344 | -0.012519 |
| 2017 | S-LAG | 0.001867 | 0.008150 | 53.483 % | 0.000041 | -0.001073 |
| 2017 | S-V | 0.017764 | 0.025842 | 57.071 % | -0.007250 | -0.012634 |
| 2018 | A | 0.000834 | 0.007646 | 55.632 % | 0.000530 | -0.000712 |
| 2018 | V | 0.003801 | 0.012636 | 56.348 % | 0.000376 | -0.003447 |
| 2018 | R | 0.000413 | 0.007114 | 55.632 % | 0.000229 | -0.003034 |
| 2018 | S | 0.001818 | 0.008882 | 55.632 % | 0.000123 | -0.001184 |
| 2018 | AV | 0.006541 | 0.027182 | 56.833 % | 0.001368 | -0.004650 |
| 2018 | S-LAG | 0.000659 | 0.007883 | 55.632 % | -0.000141 | -0.001709 |
| 2018 | S-V | 0.006563 | 0.024538 | 56.654 % | 0.000743 | -0.003422 |
| 2019 | A | 0.000287 | 0.006822 | 51.250 % | 0.000272 | -0.001244 |
| 2019 | V | 0.013717 | 0.012937 | 57.071 % | 0.004806 | 0.000200 |
| 2019 | R | 0.004188 | 0.009355 | 54.263 % | 0.002985 | 0.000809 |
| 2019 | S | 0.006619 | 0.007826 | 54.599 % | 0.001956 | 0.000782 |
| 2019 | AV | 0.019240 | 0.027914 | 58.300 % | 0.005402 | 0.000144 |
| 2019 | S-LAG | 0.002399 | 0.008035 | 53.315 % | 0.000822 | -0.000228 |
| 2019 | S-V | 0.021535 | 0.022639 | 58.550 % | 0.007023 | 0.000970 |
| 2020–2021 | A | 0.000233 | 0.003635 | 57.362 % | -0.000422 | -0.001543 |
| 2020–2021 | V | 0.001441 | 0.007189 | 57.362 % | 0.000999 | -0.002803 |
| 2020–2021 | R | 0.002392 | 0.003627 | 57.362 % | 0.002561 | -0.000153 |
| 2020–2021 | S | 0.000518 | 0.004342 | 57.362 % | 0.000729 | -0.001537 |
| 2020–2021 | AV | 0.004734 | 0.012780 | 58.168 % | -0.001153 | -0.006505 |
| 2020–2021 | S-LAG | 0.001892 | 0.004727 | 57.362 % | -0.000402 | -0.002004 |
| 2020–2021 | S-V | 0.004854 | 0.013088 | 57.509 % | 0.000529 | -0.004454 |

### Résultat discriminant
- Seuls 3/42 diagnostics dépassent leur p95 conditionnel : R 2016, AV 2016, V 2019. R 2016 et V 2019 ont également borne NLL positive, mais leur transfert 2020/21 n'est pas confirmé. AV 2016 a l'information rétrospective, mais la perte NLL hors TRAIN augmente.
- Aucun des sept raffinements 2020/21 ne dépasse le placebo. Oracle AV (le meilleur) = 58,168 % contre coarse 57,362 %, gain oracle +0,806 pp ; S, A, R, V et retard ont un gain exactement nul à l'arrondi numérique. La surprise S est non redondante comme symbole mais I=0,000518 nat, p95=0,004342, et ne change aucun signe oracle optimal dans le TEST. NLL gain S +0,000729 nat, borne −0,001537 : non confirmé. Ainsi, ni le modèle ni même la meilleure décision empirique par cellule S ne peuvent expliquer un gain directionnel sur cette fenêtre.
- La BA oracle 2020/21 du seul dernier signe = BA du témoin TRAIN 57,362 % (même score agrégé, indépendamment de la règle calculée) ; l'écart de 2,638 points à 60 % nécessiterait au moins 0,001392 nat d'information conditionnelle si ces BA étaient les optima de la même distribution. Certains raffinements dépassent ce minimum mais restent très loin de produire une décision utile : la borne est nécessaire non suffisante. Ce diagnostic ne prouve pas une limite de population du BTC.

**Conséquence** : pour prioriser une nouvelle grammaire, contrôler la quantité d'information sur la direction au-delà du dernier signe, son excès par rapport à une fragmentation comparable et son transport hors TRAIN ; ne pas sélectionner uniquement sur la qualité de reconstruction du token ou un maximum d'oracle. Pas de retune du lot effort/résultat.
